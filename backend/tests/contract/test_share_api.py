"""
Contract test for sharing a task endpoint in backend/tests/contract/test_share_api.py
Tests the task sharing functionality between users
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from backend.src.main import app
from backend.src.models.user import User
from backend.src.models.task import Task
from backend.src.models.task_collaborator import TaskCollaborator
from backend.src.db import get_session
from backend.src.services.auth_service import create_access_token


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


@pytest.fixture(name="user_token")
def user_token_fixture(session: Session):
    # Create a user
    user = User(email="testuser@example.com", password_hash="hashedpassword")
    session.add(user)
    session.commit()
    session.refresh(user)
    
    # Create a JWT token for the user
    token_data = {"sub": user.email, "user_id": user.id}
    token = create_access_token(data=token_data)
    
    return token, user.id


@pytest.fixture(name="other_user")
def other_user_fixture(session: Session):
    # Create another user to share with
    other_user = User(email="otheruser@example.com", password_hash="hashedpassword")
    session.add(other_user)
    session.commit()
    session.refresh(other_user)
    
    return other_user.id


def test_share_task_success(client: TestClient, session: Session, user_token: tuple, other_user: int):
    """
    Test successful task sharing with another user
    """
    token, user_id = user_token
    
    # Create a task for the user
    task = Task(
        title="Test Task",
        description="Description of test task",
        completed=False,
        user_id=user_id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Prepare headers with JWT token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Request data to share the task
    share_data = {
        "task_id": task.id,
        "user_id": other_user,
        "role": "viewer"
    }
    
    # Make the API request
    response = client.post(
        f"/api/{user_id}/tasks/{task.id}/share",
        json=share_data,
        headers=headers
    )
    
    # Verify response
    assert response.status_code == 201  # Created
    response_data = response.json()
    assert response_data["task_id"] == task.id
    assert response_data["user_id"] == other_user
    assert response_data["role"] == "viewer"
    
    # Verify that the collaboration was created in the database
    collaboration = session.get(TaskCollaborator, response_data["id"])
    assert collaboration is not None
    assert collaboration.task_id == task.id
    assert collaboration.user_id == other_user
    assert collaboration.role == "viewer"


def test_share_task_unauthorized_user(client: TestClient, session: Session, user_token: tuple, other_user: int):
    """
    Test that a user cannot share another user's task
    """
    token, user_id = user_token
    
    # Create another user and a task for that user
    other_task_owner = User(email="taskowner@example.com", password_hash="hashedpassword")
    session.add(other_task_owner)
    session.commit()
    session.refresh(other_task_owner)
    
    task = Task(
        title="Other User's Task",
        description="Description of other user's task",
        completed=False,
        user_id=other_task_owner.id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Prepare headers with JWT token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Request data to share the task
    share_data = {
        "task_id": task.id,
        "user_id": other_user,
        "role": "viewer"
    }
    
    # Make the API request - should fail
    response = client.post(
        f"/api/{other_task_owner.id}/tasks/{task.id}/share",
        json=share_data,
        headers=headers
    )
    
    # Verify response
    assert response.status_code == 403  # Forbidden
    response_data = response.json()
    assert "detail" in response_data


def test_share_task_already_shared(client: TestClient, session: Session, user_token: tuple, other_user: int):
    """
    Test that sharing a task that's already shared returns a conflict error
    """
    token, user_id = user_token
    
    # Create a task for the user
    task = Task(
        title="Test Task",
        description="Description of test task",
        completed=False,
        user_id=user_id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # First, share the task
    collaboration = TaskCollaborator(
        task_id=task.id,
        user_id=other_user,
        role="viewer"
    )
    session.add(collaboration)
    session.commit()
    
    # Prepare headers with JWT token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Request data to share the task again
    share_data = {
        "task_id": task.id,
        "user_id": other_user,
        "role": "editor"
    }
    
    # Make the API request - should return conflict
    response = client.post(
        f"/api/{user_id}/tasks/{task.id}/share",
        json=share_data,
        headers=headers
    )
    
    # Verify response
    assert response.status_code == 409  # Conflict
    response_data = response.json()
    assert "detail" in response_data
    assert "already shared" in response_data["detail"]


def test_share_task_nonexistent_task(client: TestClient, session: Session, user_token: tuple, other_user: int):
    """
    Test sharing a non-existent task
    """
    token, user_id = user_token
    
    # Prepare headers with JWT token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Request data to share a non-existent task
    share_data = {
        "task_id": 999,  # Non-existent task ID
        "user_id": other_user,
        "role": "viewer"
    }
    
    # Make the API request - should fail
    response = client.post(
        f"/api/{user_id}/tasks/999/share",  # Non-existent task
        json=share_data,
        headers=headers
    )
    
    # Verify response
    assert response.status_code == 404  # Not Found
    response_data = response.json()
    assert "detail" in response_data


def test_remove_task_share_success(client: TestClient, session: Session, user_token: tuple, other_user: int):
    """
    Test successfully removing a task share
    """
    token, user_id = user_token
    
    # Create a task for the user
    task = Task(
        title="Test Task",
        description="Description of test task",
        completed=False,
        user_id=user_id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Share the task first
    collaboration = TaskCollaborator(
        task_id=task.id,
        user_id=other_user,
        role="viewer"
    )
    session.add(collaboration)
    session.commit()
    session.refresh(collaboration)
    
    # Prepare headers with JWT token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Make the API request to remove the share
    response = client.delete(
        f"/api/{user_id}/tasks/{task.id}/share/{other_user}",
        headers=headers
    )
    
    # Verify response
    assert response.status_code == 200  # OK
    response_data = response.json()
    assert response_data["message"] == "Task collaboration removed successfully"
    
    # Verify that the collaboration was removed from the database
    collaboration = session.get(TaskCollaborator, collaboration.id)
    assert collaboration is None


def test_remove_task_share_unauthorized_user(client: TestClient, session: Session, user_token: tuple, other_user: int):
    """
    Test that a user cannot remove a share from another user's task
    """
    token, user_id = user_token
    
    # Create another user and a task for that user
    other_task_owner = User(email="taskowner@example.com", password_hash="hashedpassword")
    session.add(other_task_owner)
    session.commit()
    session.refresh(other_task_owner)
    
    task = Task(
        title="Other User's Task",
        description="Description of other user's task",
        completed=False,
        user_id=other_task_owner.id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Share the task with the other user first
    collaboration = TaskCollaborator(
        task_id=task.id,
        user_id=other_user,
        role="viewer"
    )
    session.add(collaboration)
    session.commit()
    
    # Prepare headers with JWT token
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Make the API request to remove the share - should fail
    response = client.delete(
        f"/api/{other_task_owner.id}/tasks/{task.id}/share/{other_user}",
        headers=headers
    )
    
    # Verify response
    assert response.status_code == 403  # Forbidden
    response_data = response.json()
    assert "detail" in response_data