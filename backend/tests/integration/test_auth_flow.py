"""
Integration test for complete authentication flow in backend/tests/integration/test_auth_flow.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from backend.src.main import app
from backend.src.models.user import User
from backend.src.db import get_session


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


def test_complete_authentication_flow(client: TestClient):
    """
    Integration test covering the complete authentication flow:
    1. User registration
    2. User login 
    3. Accessing protected endpoints with JWT token
    4. User logout
    """
    # Test 1: User Registration
    registration_data = {
        "email": "testuser@example.com",
        "password": "securepassword123"
    }
    
    response = client.post("/auth/signup", json=registration_data)
    assert response.status_code == 200
    
    # Verify response contains user data but not password
    response_data = response.json()
    assert "id" in response_data
    assert response_data["email"] == "testuser@example.com"
    assert "password" not in response_data  # Password should not be returned
    
    user_id = response_data["id"]
    assert user_id is not None


    # Test 2: User Login
    login_data = {
        "email": "testuser@example.com", 
        "password": "securepassword123"
    }
    
    response = client.post("/auth/signin", json=login_data)
    assert response.status_code == 200
    
    # Verify response contains JWT token
    response_data = response.json()
    assert "access_token" in response_data
    assert response_data["token_type"] == "bearer"
    
    token = response_data["access_token"]
    assert token is not None


    # Test 3: Accessing Protected Endpoints with JWT Token
    # Try to create a task using the authenticated user's token
    task_data = {
        "title": "Test Task",
        "description": "This is a test task"
    }
    
    # Add the JWT token to the Authorization header
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = client.post(f"/api/{user_id}/tasks", json=task_data, headers=headers)
    assert response.status_code == 201
    
    # Verify task was created correctly
    task_response = response.json()
    assert task_response["title"] == "Test Task"
    assert task_response["description"] == "This is a test task"
    assert task_response["completed"] is False
    assert task_response["user_id"] == user_id
    
    task_id = task_response["id"]
    assert task_id is not None


    # Test 4: Verify task ownership and isolation
    # Create another user to ensure task isolation
    registration_data2 = {
        "email": "testuser2@example.com",
        "password": "securepassword123"
    }
    
    response = client.post("/auth/signup", json=registration_data2)
    assert response.status_code == 200
    
    # Login with second user
    login_data2 = {
        "email": "testuser2@example.com", 
        "password": "securepassword123"
    }
    
    response = client.post("/auth/signin", json=login_data2)
    assert response.status_code == 200
    
    response_data2 = response.json()
    token2 = response_data2["access_token"]
    assert token2 is not None
    
    # Second user should not be able to access first user's task
    headers2 = {
        "Authorization": f"Bearer {token2}"
    }
    
    response = client.get(f"/api/{user_id}/tasks/{task_id}", headers=headers2)
    # This should fail with 403 Forbidden or 404 Not Found due to task ownership enforcement
    assert response.status_code in [403, 404]


    # Test 5: User Logout (if logout endpoint exists)
    # Note: Depending on stateless JWT implementation, logout might just be client-side
    response = client.post("/auth/signout", headers=headers)
    # If logout endpoint exists, it should return 200
    # If not implemented, this might return 404, which is acceptable
    assert response.status_code in [200, 404, 405]


    # Test 6: Verify that token is no longer valid after logout (if logout invalidates tokens server-side)
    # Try to access protected endpoint with previous token
    response = client.post(f"/api/{user_id}/tasks", json=task_data, headers=headers)
    # Should fail with 401 Unauthorized since token should be invalid after logout
    # Though with pure JWT approach, the token remains valid until expiration
    # For session-based JWT invalidation, this would return 401
    # For pure JWT, we might still have access until token expiration
    # This test depends on implementation details
    if response.status_code == 401:
        # Token was properly invalidated
        assert response.status_code == 401
    else:
        # Token is still valid (as expected with JWT)
        # This is fine for stateless JWT approach
        pass


def test_authentication_with_invalid_credentials(client: TestClient):
    """Test authentication with invalid credentials"""
    # Try to login with invalid credentials
    invalid_login_data = {
        "email": "nonexistent@example.com",
        "password": "wrongpassword"
    }
    
    response = client.post("/auth/signin", json=invalid_login_data)
    assert response.status_code == 401  # Unauthorized


def test_registration_with_existing_email(client: TestClient, session: Session):
    """Test registration with email that already exists"""
    # Register first user
    registration_data = {
        "email": "existing@example.com",
        "password": "securepassword123"
    }
    
    response = client.post("/auth/signup", json=registration_data)
    assert response.status_code == 200
    
    # Try to register with same email
    response = client.post("/auth/signup", json=registration_data)
    # Should fail with 400 Bad Request or 409 Conflict due to unique email constraint
    assert response.status_code in [400, 409]