from fastapi import APIRouter, HTTPException, Depends, status
from sqlmodel import Session, select
from typing import List
import logging

from ..db import get_session
from ..models.task import Task, TaskBase
from ..models.user import User
from ..models.task_collaborator import TaskCollaborator, TaskCollaboratorCreate
from ..services.auth_service import (
    get_current_user_id,
    verify_user_can_access_task,
    verify_user_can_modify_task
)
from ..services.task_service import TaskService

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/{user_id}", tags=["tasks"])


@router.get("/tasks", response_model=List[Task])
def get_tasks(user_id: int, current_user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)):
    """
    Retrieve all tasks for a specific user.
    Implements user isolation by ensuring user can only access their own tasks.
    Now also includes tasks that the user collaborates on.
    """
    if user_id != current_user_id:
        logger.warning(f"User {current_user_id} attempted to access tasks of user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have access to tasks of another user"
        )

    logger.info(f"User {current_user_id} retrieving tasks")
    tasks = TaskService.get_user_tasks(session, user_id)
    return tasks


@router.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(user_id: int, task_data: TaskBase, current_user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)):
    """
    Create a new task for a specific user.
    Implements user isolation by ensuring user can only create tasks for themselves.
    """
    if user_id != current_user_id:
        logger.warning(f"User {current_user_id} attempted to create task for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have permission to create tasks for another user"
        )

    logger.info(f"User {current_user_id} creating new task")
    task = TaskService.create_task(session, task_data, user_id)
    return task


@router.get("/tasks/{id}", response_model=Task)
def get_task(user_id: int, id: int, current_user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)):
    """
    Retrieve a specific task by ID for a specific user.
    Implements user isolation by ensuring user can only access their own tasks.
    Now also allows access for collaborators.
    """
    # Check if the current user can access this task (either owner or collaborator)
    if not verify_user_can_access_task(session, current_user_id, id):
        logger.warning(f"User {current_user_id} attempted to access task {id} without permission")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have access to the specified task"
        )

    logger.info(f"User {current_user_id} retrieving task {id}")

    # Get the task by ID directly rather than by user ID to allow for collaborator access
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the user is either the owner or a collaborator
    if task.user_id != current_user_id:
        # If not the owner, ensure they are a collaborator
        collaboration = session.exec(
            select(TaskCollaborator)
            .where(TaskCollaborator.task_id == id)
            .where(TaskCollaborator.user_id == current_user_id)
        ).first()
        if not collaboration:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User does not have access to the specified task"
            )

    return task


@router.put("/tasks/{id}", response_model=Task)
def update_task(user_id: int, id: int, task_data: TaskBase, current_user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)):
    """
    Update a specific task completely for a specific user.
    Implements user isolation by ensuring user can only update their own tasks.
    Now also allows modification for collaborators with appropriate permissions.
    """
    # Check if the current user can modify this task (either owner or authorized collaborator)
    if not verify_user_can_modify_task(session, current_user_id, id):
        logger.warning(f"User {current_user_id} attempted to update task {id} without permission")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have permission to update the specified task"
        )

    logger.info(f"User {current_user_id} updating task {id}")

    # Get the task by ID directly
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Update the task for the appropriate user
    updated_task = TaskService.update_task(session, id, task.user_id, task_data)

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return updated_task


@router.delete("/tasks/{id}")
def delete_task(user_id: int, id: int, current_user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)):
    """
    Delete a specific task for a specific user.
    Implements user isolation by ensuring user can only delete their own tasks.
    Now also allows deletion for task owners only (not collaborators).
    """
    # Only the task owner can delete the task, not collaborators
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != current_user_id:
        logger.warning(f"User {current_user_id} attempted to delete task {id} without permission")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have permission to delete the specified task"
        )

    logger.info(f"User {current_user_id} deleting task {id}")
    success = TaskService.delete_task(session, id, task.user_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {"message": "Task deleted successfully"}


@router.patch("/tasks/{id}/complete", response_model=Task)
def update_task_completion(user_id: int, id: int, completed: bool, current_user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)):
    """
    Toggle the completion status of a specific task.
    Implements user isolation by ensuring user can only update their own tasks.
    Now also allows modification for collaborators with appropriate permissions.
    """
    # Check if the current user can modify this task (either owner or authorized collaborator)
    if not verify_user_can_modify_task(session, current_user_id, id):
        logger.warning(f"User {current_user_id} attempted to update completion status of task {id} without permission")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have permission to update the specified task"
        )

    logger.info(f"User {current_user_id} updating completion status of task {id} to {completed}")
    task = TaskService.toggle_task_completion(session, id, user_id, completed)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@router.post("/tasks/{id}/share", response_model=TaskCollaborator, status_code=status.HTTP_201_CREATED)
def share_task(
    user_id: int,
    id: int,
    collaborator_data: TaskCollaboratorCreate,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Share a task with another user by creating a TaskCollaborator record.
    Only the task owner can share their tasks with others.
    """
    if user_id != current_user_id:
        logger.warning(f"User {current_user_id} attempted to share task {id} that doesn't belong to them")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have permission to share the specified task"
        )

    # Verify that the task exists and belongs to the current user
    task = session.get(Task, id)
    if not task or task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    logger.info(f"User {current_user_id} sharing task {id} with user {collaborator_data.user_id}")

    # Check if the collaboration already exists
    existing_collaboration = session.exec(
        select(TaskCollaborator)
        .where(TaskCollaborator.task_id == id)
        .where(TaskCollaborator.user_id == collaborator_data.user_id)
    ).first()

    if existing_collaboration:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Task is already shared with this user"
        )

    # Create the task collaboration
    task_collaborator = TaskCollaborator(
        task_id=id,
        user_id=collaborator_data.user_id,
        role=collaborator_data.role
    )
    session.add(task_collaborator)
    session.commit()
    session.refresh(task_collaborator)

    return task_collaborator


@router.delete("/tasks/{id}/share/{collaborator_user_id}")
def remove_task_share(
    user_id: int,
    id: int,
    collaborator_user_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Remove a user's access to a task by deleting the TaskCollaborator record.
    Only the task owner can remove collaborators.
    """
    if user_id != current_user_id:
        logger.warning(f"User {current_user_id} attempted to remove collaborator from task {id} that doesn't belong to them")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User does not have permission to remove collaborators from the specified task"
        )

    # Verify that the task exists and belongs to the current user
    task = session.get(Task, id)
    if not task or task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    logger.info(f"User {current_user_id} removing collaborator {collaborator_user_id} from task {id}")

    # Find the task collaboration
    collaboration = session.exec(
        select(TaskCollaborator)
        .where(TaskCollaborator.task_id == id)
        .where(TaskCollaborator.user_id == collaborator_user_id)
    ).first()

    if not collaboration:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task collaboration not found"
        )

    # Remove the task collaboration
    session.delete(collaboration)
    session.commit()

    return {"message": "Task collaboration removed successfully"}