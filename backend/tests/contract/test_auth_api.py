import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from httpx import AsyncClient

from backend.src.main import app
from backend.src.models.user import User
from backend.src.db import engine


@pytest.fixture(name="session")
def session_fixture():
    # Using in-memory database for testing
    engine_test = create_engine(
        "sqlite:///:memory:",
        echo=True,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(bind=engine_test)
    with Session(engine_test) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture():
    with TestClient(app) as client:
        yield client


def test_user_registration_contract(client: TestClient, session: Session):
    """Contract test for user registration endpoint"""
    
    # Prepare registration data
    registration_data = {
        "email": "newuser@example.com",
        "password": "securepassword123"
    }
    
    # Make request to register user
    response = client.post("/auth/signup", json=registration_data)
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    
    # Verify response structure
    assert "user_id" in data
    assert "email" in data
    assert "access_token" in data
    assert "token_type" in data
    
    # Verify values
    assert data["email"] == "newuser@example.com"
    assert data["token_type"] == "bearer"
    assert isinstance(data["user_id"], int)
    assert len(data["access_token"]) > 0  # Token should not be empty


def test_user_login_contract(client: TestClient, session: Session):
    """Contract test for user login endpoint"""
    
    # First register a user
    registration_data = {
        "email": "loginuser@example.com",
        "password": "anothersecurepassword"
    }
    
    register_response = client.post("/auth/signup", json=registration_data)
    assert register_response.status_code == 200
    
    # Now try to log in with the registered user
    login_data = {
        "email": "loginuser@example.com",
        "password": "anothersecurepassword"
    }
    
    response = client.post("/auth/signin", json=login_data)
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    
    # Verify response structure
    assert "user_id" in data
    assert "email" in data
    assert "access_token" in data
    assert "token_type" in data
    
    # Verify values
    assert data["email"] == "loginuser@example.com"
    assert data["token_type"] == "bearer"
    assert isinstance(data["user_id"], int)
    assert len(data["access_token"]) > 0  # Token should not be empty


def test_user_logout_contract(client: TestClient, session: Session):
    """Contract test for user logout endpoint"""
    
    # Register and login a user first to get a token
    registration_data = {
        "email": "logoutuser@example.com",
        "password": "yetanotherpassword"
    }
    
    register_response = client.post("/auth/signup", json=registration_data)
    assert register_response.status_code == 200
    
    login_data = {
        "email": "logoutuser@example.com",
        "password": "yetanotherpassword"
    }
    
    login_response = client.post("/auth/signin", json=login_data)
    assert login_response.status_code == 200
    
    token = login_response.json()["access_token"]
    
    # Perform logout
    response = client.post("/auth/signout", headers={"Authorization": f"Bearer {token}"})
    
    # Assert response structure and status
    assert response.status_code == 200
    data = response.json()
    
    # Verify the logout response
    assert "message" in data
    assert data["message"] == "Successfully signed out"