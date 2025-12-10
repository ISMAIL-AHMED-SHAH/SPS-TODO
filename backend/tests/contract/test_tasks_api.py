import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from backend.src.main import app
from backend.src.models.user import User
from backend.src.models.task import Task
from backend.src.services.auth_service import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from datetime import timedelta


@pytest.fixture(name="engine")
def engine_fixture():
    engine = create_engine(
        "sqlite:///:memory:",
        echo=True,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture(name="session")
def session_fixture(engine):
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(engine):
    with TestClient(app) as client:
        yield client


@pytest.fixture(name="user")
def user_fixture(session):
    user = User(email="test@example.com", password_hash="hashed_password")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def test_get_tasks_contract(client: TestClient, session: Session, user: User):
    """Contract test for GET /api/{user_id}/tasks endpoint"""
    # Create a test task
    task = Task(
        title="Test Task",
        description="Test Description",
        completed=False,
        user_id=user.id
    )
    session.add(task)
    session.commit()
    
    # Create an access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    # Test GET /api/{user_id}/tasks
    response = client.get(
        f"/api/{user.id}/tasks",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    
    # Verify task structure
    task_data = data[0]
    assert "id" in task_data
    assert "user_id" in task_data
    assert "title" in task_data
    assert "description" in task_data
    assert "completed" in task_data
    assert "created_at" in task_data
    assert "updated_at" in task_data
    
    # Verify values
    assert task_data["title"] == "Test Task"
    assert task_data["description"] == "Test Description"
    assert task_data["completed"] is False
    assert task_data["user_id"] == user.id


def test_post_tasks_contract(client: TestClient, session: Session, user: User):
    """Contract test for POST /api/{user_id}/tasks endpoint"""
    # Create an access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    # Test POST /api/{user_id}/tasks
    task_data = {
        "title": "New Task",
        "description": "New Description"
    }
    response = client.post(
        f"/api/{user.id}/tasks",
        json=task_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Assert response structure and status
    assert response.status_code == 201
    data = response.json()
    
    # Verify task structure
    assert "id" in data
    assert "user_id" in data
    assert "title" in data
    assert "description" in data
    assert "completed" in data
    assert "created_at" in data
    assert "updated_at" in data
    
    # Verify values
    assert data["title"] == "New Task"
    assert data["description"] == "New Description"
    assert data["completed"] is False
    assert data["user_id"] == user.id


def test_get_task_by_id_contract(client: TestClient, session: Session, user: User):
    """Contract test for GET /api/{user_id}/tasks/{id} endpoint"""
    # Create a test task
    task = Task(
        title="Test Task",
        description="Test Description",
        completed=False,
        user_id=user.id
    )
    session.add(task)
    session.commit()
    
    # Create an access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    # Test GET /api/{user_id}/tasks/{id}
    response = client.get(
        f"/api/{user.id}/tasks/{task.id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    
    # Verify task structure
    assert "id" in data
    assert "user_id" in data
    assert "title" in data
    assert "description" in data
    assert "completed" in data
    assert "created_at" in data
    assert "updated_at" in data
    
    # Verify values
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["completed"] is False
    assert data["user_id"] == user.id


def test_put_task_contract(client: TestClient, session: Session, user: User):
    """Contract test for PUT /api/{user_id}/tasks/{id} endpoint"""
    # Create a test task
    task = Task(
        title="Old Task Title",
        description="Old Description",
        completed=False,
        user_id=user.id
    )
    session.add(task)
    session.commit()
    
    # Create an access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    # Test PUT /api/{user_id}/tasks/{id}
    updated_task_data = {
        "title": "Updated Task",
        "description": "Updated Description",
        "completed": True
    }
    response = client.put(
        f"/api/{user.id}/tasks/{task.id}",
        json=updated_task_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    
    # Verify task structure
    assert "id" in data
    assert "user_id" in data
    assert "title" in data
    assert "description" in data
    assert "completed" in data
    assert "created_at" in data
    assert "updated_at" in data
    
    # Verify updated values
    assert data["title"] == "Updated Task"
    assert data["description"] == "Updated Description"
    assert data["completed"] is True
    assert data["user_id"] == user.id


def test_delete_task_contract(client: TestClient, session: Session, user: User):
    """Contract test for DELETE /api/{user_id}/tasks/{id} endpoint"""
    # Create a test task
    task = Task(
        title="Task to Delete",
        description="Description to Delete",
        completed=False,
        user_id=user.id
    )
    session.add(task)
    session.commit()
    
    # Create an access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    # Test DELETE /api/{user_id}/tasks/{id}
    response = client.delete(
        f"/api/{user.id}/tasks/{task.id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Task deleted successfully"}
    
    # Verify task was actually deleted
    response = client.get(
        f"/api/{user.id}/tasks/{task.id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 404


def test_patch_task_complete_contract(client: TestClient, session: Session, user: User):
    """Contract test for PATCH /api/{user_id}/tasks/{id}/complete endpoint"""
    # Create a test task
    task = Task(
        title="Task to Complete",
        description="Description for completion",
        completed=False,
        user_id=user.id
    )
    session.add(task)
    session.commit()
    
    # Create an access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(
        data={"sub": user.email, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    # Test PATCH /api/{user_id}/tasks/{id}/complete
    response = client.patch(
        f"/api/{user.id}/tasks/{task.id}/complete",
        json={"completed": True},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    
    # Verify task structure
    assert "id" in data
    assert "user_id" in data
    assert "title" in data
    assert "description" in data
    assert "completed" in data
    assert "created_at" in data
    assert "updated_at" in data
    
    # Verify that the task is now completed
    assert data["completed"] is True
    assert data["title"] == "Task to Complete"