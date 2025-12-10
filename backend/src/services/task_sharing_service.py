"""
Task sharing service for backend/src/services/task_sharing_service.py
Handles the business logic for sharing tasks with other users
"""

from sqlmodel import Session, select
from typing import Optional, List
from datetime import datetime
import logging

from ..models.task import Task
from ..models.user import User
from ..models.task_collaborator import TaskCollaborator
from ..services.auth_service import verify_user_owns_task


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TaskSharingService:
    """
    Service class to handle task sharing operations between users
    """
    
    @staticmethod
    def create_task_collaborator(
        session: Session,
        task_id: int,
        owner_user_id: int,
        collaborator_user_id: int,
        role: str = "viewer"
    ) -> Optional[TaskCollaborator]:
        """
        Share a task with another user by creating a TaskCollaborator record.
        Only the task owner can share their tasks with others.
        """
        # Verify that the task exists and belongs to the owner
        if not verify_user_owns_task(session, owner_user_id, task_id):
            logger.warning(f"User {owner_user_id} attempted to share task {task_id} that doesn't belong to them")
            raise ValueError("Task not found or does not belong to the user")
        
        # Check if the collaboration already exists
        existing_collaboration = session.exec(
            select(TaskCollaborator)
            .where(TaskCollaborator.task_id == task_id)
            .where(TaskCollaborator.user_id == collaborator_user_id)
        ).first()
        
        if existing_collaboration:
            # If collaboration exists, update the role
            existing_collaboration.role = role
            existing_collaboration.updated_at = datetime.now()
            session.add(existing_collaboration)
            session.commit()
            session.refresh(existing_collaboration)
            logger.info(f"Updated role of user {collaborator_user_id} on task {task_id} to {role}")
            return existing_collaboration
        
        # Additional check to prevent users from sharing with themselves
        if owner_user_id == collaborator_user_id:
            logger.warning(f"User {owner_user_id} attempted to share task {task_id} with themselves")
            raise ValueError("Cannot share task with oneself")
        
        # Create the task collaboration
        task_collaborator = TaskCollaborator(
            task_id=task_id,
            user_id=collaborator_user_id,
            role=role
        )
        session.add(task_collaborator)
        session.commit()
        session.refresh(task_collaborator)
        
        logger.info(f"User {owner_user_id} shared task {task_id} with user {collaborator_user_id} as {role}")
        return task_collaborator

    @staticmethod
    def remove_task_collaborator(
        session: Session,
        task_id: int,
        owner_user_id: int,  # The task owner who's removing access
        collaborator_user_id: int  # The user whose access is being removed
    ) -> bool:
        """
        Remove a user's access to a task by deleting the TaskCollaborator record.
        Only the task owner can remove collaborators.
        """
        # Verify that the requesting user is the task owner
        if not verify_user_owns_task(session, owner_user_id, task_id):
            logger.warning(f"User {owner_user_id} attempted to remove collaborator from task {task_id} that doesn't belong to them")
            return False
        
        # Find the task collaboration to remove
        collaboration = session.exec(
            select(TaskCollaborator)
            .where(TaskCollaborator.task_id == task_id)
            .where(TaskCollaborator.user_id == collaborator_user_id)
        ).first()
        
        if not collaboration:
            logger.warning(f"No collaboration found between task {task_id} and user {collaborator_user_id}")
            return False
        
        # Remove the collaboration
        session.delete(collaboration)
        session.commit()
        
        logger.info(f"User {owner_user_id} removed collaborator {collaborator_user_id} from task {task_id}")
        return True

    @staticmethod
    def get_task_collaborators(
        session: Session,
        task_id: int,
        owner_user_id: int
    ) -> List[dict]:
        """
        Get all collaborators for a specific task.
        Only the task owner can view the collaborators.
        """
        # Verify that the requesting user is the task owner
        if not verify_user_owns_task(session, owner_user_id, task_id):
            logger.warning(f"User {owner_user_id} attempted to access collaborators for task {task_id} that doesn't belong to them")
            return []
        
        # Get all collaborators for the task
        collaborations = session.exec(
            select(TaskCollaborator)
            .where(TaskCollaborator.task_id == task_id)
        ).all()
        
        # Convert to a list of dictionaries with additional user information
        collaborators_info = []
        for collab in collaborations:
            # Get the user information for the collaborator
            collaborator_user = session.get(User, collab.user_id)
            collaborator_info = {
                "id": collab.id,
                "task_id": collab.task_id,
                "user_id": collab.user_id,
                "role": collab.role,
                "created_at": collab.created_at,
                "updated_at": collab.updated_at,
                "collaborator_email": collaborator_user.email if collaborator_user else "unknown"
            }
            collaborators_info.append(collaborator_info)
        
        logger.info(f"Retrieved {len(collaborators_info)} collaborators for task {task_id}")
        return collaborators_info

    @staticmethod
    def update_collaborator_role(
        session: Session,
        task_id: int,
        owner_user_id: int,
        collaborator_user_id: int,
        new_role: str
    ) -> Optional[TaskCollaborator]:
        """
        Update the role of a collaborator on a task.
        Only the task owner can update collaborator roles.
        Allowed roles: 'viewer', 'editor', 'admin'
        """
        # Verify that the requesting user is the task owner
        if not verify_user_owns_task(session, owner_user_id, task_id):
            logger.warning(f"User {owner_user_id} attempted to update collaborator role on task {task_id} that doesn't belong to them")
            return None
        
        # Validate role
        valid_roles = ["viewer", "editor", "admin"]
        if new_role not in valid_roles:
            raise ValueError(f"Invalid role: {new_role}. Valid roles are: {valid_roles}")
        
        # Find the task collaboration to update
        collaboration = session.exec(
            select(TaskCollaborator)
            .where(TaskCollaborator.task_id == task_id)
            .where(TaskCollaborator.user_id == collaborator_user_id)
        ).first()
        
        if not collaboration:
            logger.warning(f"No collaboration found between task {task_id} and user {collaborator_user_id}")
            return None
        
        # Update the role
        old_role = collaboration.role
        collaboration.role = new_role
        collaboration.updated_at = datetime.now()
        session.add(collaboration)
        session.commit()
        session.refresh(collaboration)
        
        logger.info(f"Updated role of user {collaborator_user_id} on task {task_id} from {old_role} to {new_role}")
        return collaboration

    @staticmethod
    def user_can_access_task(
        session: Session,
        user_id: int,
        task_id: int
    ) -> bool:
        """
        Check if a user can access a specific task.
        This includes both task owners and collaborators with appropriate permissions.
        """
        # First check if the user is the owner of the task
        task = session.get(Task, task_id)
        if task and task.user_id == user_id:
            return True
        
        # Then check if the user is a collaborator on this task
        collaboration = session.exec(
            select(TaskCollaborator)
            .where(TaskCollaborator.task_id == task_id)
            .where(TaskCollaborator.user_id == user_id)
        ).first()
        
        return collaboration is not None