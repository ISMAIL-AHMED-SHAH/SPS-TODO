"""
TaskCollaborator model for backend/src/models/task_collaborator.py
SQLModel model for task sharing functionality
"""
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship, Column, DateTime
from pydantic import validator
from .task import Task
from .user import User


class TaskCollaboratorBase(SQLModel):
    """Base class for TaskCollaborator with common fields"""
    task_id: int = Field(foreign_key="task.id")
    user_id: int = Field(foreign_key="user.id")
    role: str = Field(default="viewer")  # viewer, editor, admin


class TaskCollaborator(TaskCollaboratorBase, table=True):
    """TaskCollaborator model for tracking which users can access which tasks"""
    __tablename__ = "task_collaborator"

    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: Optional[datetime] = Field(
        sa_column=Column(DateTime, default=datetime.now)
    )
    updated_at: Optional[datetime] = Field(
        sa_column=Column(DateTime, default=datetime.now, onupdate=datetime.now)
    )
    
    # Relationships
    task: Task = Relationship(back_populates="collaborators")
    user: User = Relationship(back_populates="task_collaborations")


class TaskCollaboratorCreate(TaskCollaboratorBase):
    """Model for creating a new TaskCollaborator"""
    task_id: int
    user_id: int
    role: str = "viewer"

    @validator("role")
    def validate_role(cls, v):
        allowed_roles = ["viewer", "editor", "admin"]
        if v not in allowed_roles:
            raise ValueError(f"Role must be one of {allowed_roles}")
        return v


class TaskCollaboratorRead(TaskCollaboratorBase):
    """Model for reading TaskCollaborator with additional information"""
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    
    # Add user and task details to the response
    task_title: Optional[str] = None
    collaborator_email: Optional[str] = None