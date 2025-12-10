from typing import List, Optional
from sqlmodel import Session, select
from fastapi import HTTPException, status

from ..models.task import Task, TaskBase
from ..models.user import User
from .auth_service import verify_user_owns_task


class TaskService:
    """Service class to handle task-related business logic."""

    @staticmethod
    def get_user_tasks(session: Session, user_id: int) -> List[Task]:
        """
        Retrieve all tasks for a specific user.

        Args:
            session: Database session
            user_id: ID of the user whose tasks to retrieve

        Returns:
            List of tasks belonging to the user
        """
        statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
        tasks = session.exec(statement).all()
        return tasks

    @staticmethod
    def get_task_by_id(session: Session, task_id: int, user_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by ID for a specific user.
        Implements user isolation by ensuring user can only access their own tasks.

        Args:
            session: Database session
            task_id: ID of the task to retrieve
            user_id: ID of the user who owns the task

        Returns:
            Task if found and belongs to user, None otherwise
        """
        if not verify_user_owns_task(session, user_id, task_id):
            return None

        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.exec(statement).first()
        return task

    @staticmethod
    def create_task(session: Session, task_data: TaskBase, user_id: int) -> Task:
        """
        Create a new task for a specific user.
        Implements user isolation by ensuring task is assigned to the requesting user.

        Args:
            session: Database session
            task_data: Task data to create
            user_id: ID of the user for whom to create the task

        Returns:
            Created task
        """
        # Verify the user exists
        user_exists = session.exec(select(User).where(User.id == user_id)).first()
        if not user_exists:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        task = Task(**task_data.dict(), user_id=user_id)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def update_task(session: Session, task_id: int, user_id: int, task_data: TaskBase) -> Optional[Task]:
        """
        Update a specific task for a specific user.
        Implements user isolation by only allowing updates to user's own tasks.

        Args:
            session: Database session
            task_id: ID of the task to update
            user_id: ID of the user who owns the task
            task_data: New task data

        Returns:
            Updated task if successful, None if not found
        """
        task = TaskService.get_task_by_id(session, task_id, user_id)
        if not task:
            return None

        # Update task with new data
        for field, value in task_data.dict(exclude_unset=True).items():
            setattr(task, field, value)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def delete_task(session: Session, task_id: int, user_id: int) -> bool:
        """
        Delete a specific task for a specific user.
        Implements user isolation by only allowing deletion of user's own tasks.

        Args:
            session: Database session
            task_id: ID of the task to delete
            user_id: ID of the user who owns the task

        Returns:
            True if task was deleted, False if not found
        """
        task = TaskService.get_task_by_id(session, task_id, user_id)
        if not task:
            return False

        session.delete(task)
        session.commit()
        return True

    @staticmethod
    def toggle_task_completion(session: Session, task_id: int, user_id: int, completed: bool) -> Optional[Task]:
        """
        Toggle the completion status of a specific task.
        Implements user isolation by only allowing updates to user's own tasks.

        Args:
            session: Database session
            task_id: ID of the task to update
            user_id: ID of the user who owns the task
            completed: New completion status

        Returns:
            Updated task if successful, None if not found
        """
        task = TaskService.get_task_by_id(session, task_id, user_id)
        if not task:
            return None

        task.completed = completed
        session.add(task)
        session.commit()
        session.refresh(task)
        return task