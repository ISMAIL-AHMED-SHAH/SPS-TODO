"""
Unit tests for the task sharing service in backend/tests/unit/test_task_sharing_service.py
Tests the task sharing functionality without external dependencies
"""
import pytest
from unittest.mock import Mock, patch, MagicMock
from sqlmodel import Session, select
from datetime import datetime

from backend.src.models.task import Task
from backend.src.models.user import User
from backend.src.models.task_collaborator import TaskCollaborator
from backend.src.services.task_sharing_service import TaskSharingService


@pytest.fixture(name="mock_session")
def fixture_mock_session():
    """Create a mock database session for testing"""
    return Mock(spec=Session)


@pytest.fixture(name="mock_task")
def fixture_mock_task():
    """Create a mock task for testing"""
    task = Mock(spec=Task)
    task.id = 1
    task.user_id = 1
    return task


@pytest.fixture(name="mock_user")
def fixture_mock_user():
    """Create a mock user for testing"""
    user = Mock(spec=User)
    user.id = 1
    user.email = "test@example.com"
    return user


def test_create_task_collaborator_success(mock_session, mock_task, mock_user):
    """Test successful creation of a task collaborator"""
    # Arrange
    task_id = 1
    user_id = 2  # Different user to share with
    role = "editor"
    
    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Mock the database query result to simulate that the task exists
    with patch('backend.src.services.task_sharing_service.select') as mock_select, \
         patch('backend.src.services.task_sharing_service.Task') as mock_task_model, \
         patch('backend.src.services.task_sharing_service.TaskCollaborator') as mock_collaborator_model:
        
        # Mock the task existence check
        mock_session.exec.return_value.first.return_value = mock_task
        
        # Act
        result = service.create_task_collaborator(
            session=mock_session,
            task_id=task_id,
            owner_user_id=mock_task.user_id,
            collaborator_user_id=user_id,
            role=role
        )

        # Assert
        # Verify that the session.add was called to add the collaborator
        assert result is not None
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()


def test_create_task_collaborator_nonexistent_task(mock_session):
    """Test that creating a collaborator for a nonexistent task fails"""
    # Arrange
    task_id = 999  # Non-existent task
    owner_user_id = 1
    collaborator_user_id = 2
    role = "viewer"
    
    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Mock the database query result to simulate that the task does not exist
    mock_session.exec.return_value.first.return_value = None

    # Act & Assert
    with pytest.raises(ValueError, match="Task not found or does not belong to the user"):
        service.create_task_collaborator(
            session=mock_session,
            task_id=task_id,
            owner_user_id=owner_user_id,
            collaborator_user_id=collaborator_user_id,
            role=role
        )


def test_create_task_collaborator_same_user(mock_session, mock_task):
    """Test that a user cannot share their own task with themselves"""
    # Arrange
    task_id = 1
    owner_user_id = 1  # Same as task owner
    collaborator_user_id = 1  # Same as task owner
    role = "editor"
    
    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Act & Assert
    with pytest.raises(ValueError, match="Cannot share task with oneself"):
        service.create_task_collaborator(
            session=mock_session,
            task_id=task_id,
            owner_user_id=owner_user_id,
            collaborator_user_id=collaborator_user_id,
            role=role
        )


def test_remove_task_collaborator_success(mock_session):
    """Test successful removal of a task collaborator"""
    # Arrange
    task_id = 1
    owner_user_id = 1
    collaborator_user_id = 2
    
    # Create a mock collaborator object
    mock_collaborator = Mock(spec=TaskCollaborator)
    mock_collaborator.id = 1
    
    # Mock the query result to find the collaboration
    mock_session.exec.return_value.first.return_value = mock_collaborator

    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Act
    result = service.remove_task_collaborator(
        session=mock_session,
        task_id=task_id,
        owner_user_id=owner_user_id,
        collaborator_user_id=collaborator_user_id
    )

    # Assert
    assert result is True
    mock_session.delete.assert_called_once_with(mock_collaborator)
    mock_session.commit.assert_called_once()


def test_remove_task_collaborator_not_found(mock_session):
    """Test that removing a non-existent collaborator returns False"""
    # Arrange
    task_id = 1
    owner_user_id = 1
    collaborator_user_id = 2
    
    # Mock the query result to return None (no collaboration found)
    mock_session.exec.return_value.first.return_value = None

    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Act
    result = service.remove_task_collaborator(
        session=mock_session,
        task_id=task_id,
        owner_user_id=owner_user_id,
        collaborator_user_id=collaborator_user_id
    )

    # Assert
    assert result is False


def test_get_task_collaborators_success(mock_session, mock_task):
    """Test successful retrieval of task collaborators"""
    # Arrange
    task_id = 1
    owner_user_id = 1
    
    # Create mock collaborators
    mock_collaborator1 = Mock(spec=TaskCollaborator)
    mock_collaborator1.user_id = 2
    mock_collaborator1.role = "viewer"
    
    mock_collaborator2 = Mock(spec=TaskCollaborator)
    mock_collaborator2.user_id = 3
    mock_collaborator2.role = "editor"

    mock_collaborators = [mock_collaborator1, mock_collaborator2]
    
    # Mock the session.exec method to return the mock collaborators
    mock_query_result = Mock()
    mock_query_result.all.return_value = mock_collaborators
    mock_session.exec.return_value = mock_query_result

    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Act
    result = service.get_task_collaborators(
        session=mock_session,
        task_id=task_id,
        owner_user_id=owner_user_id
    )

    # Assert
    assert len(result) == 2
    assert result[0]['user_id'] == 2
    assert result[0]['role'] == 'viewer'
    assert result[1]['user_id'] == 3
    assert result[1]['role'] == 'editor'


def test_update_collaborator_role_success(mock_session):
    """Test successful update of a collaborator's role"""
    # Arrange
    task_id = 1
    owner_user_id = 1
    collaborator_user_id = 2
    new_role = "admin"
    
    # Create a mock collaborator object
    mock_collaborator = Mock(spec=TaskCollaborator)
    mock_collaborator.id = 1
    mock_collaborator.role = "viewer"  # Original role
    
    # Mock the query result to find the collaboration
    mock_session.exec.return_value.first.return_value = mock_collaborator

    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Act
    result = service.update_collaborator_role(
        session=mock_session,
        task_id=task_id,
        owner_user_id=owner_user_id,
        collaborator_user_id=collaborator_user_id,
        new_role=new_role
    )

    # Assert
    assert result is not None
    assert result.role == new_role  # Verify the role was updated
    mock_session.add.assert_called_once_with(mock_collaborator)
    mock_session.commit.assert_called_once()


def test_update_collaborator_role_not_found(mock_session):
    """Test that updating a non-existent collaborator returns None"""
    # Arrange
    task_id = 1
    owner_user_id = 1
    collaborator_user_id = 2
    new_role = "admin"
    
    # Mock the query result to return None (no collaboration found)
    mock_session.exec.return_value.first.return_value = None

    # Create the TaskSharingService instance
    service = TaskSharingService()

    # Act
    result = service.update_collaborator_role(
        session=mock_session,
        task_id=task_id,
        owner_user_id=owner_user_id,
        collaborator_user_id=collaborator_user_id,
        new_role=new_role
    )

    # Assert
    assert result is None