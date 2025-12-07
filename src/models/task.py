"""
Task model for the Todo Console Application.

This module defines the Task entity with its attributes and basic operations.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """
    Enum representing the possible statuses of a task.
    """
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """
    Represents a single todo item with id, title, description, and status.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Required title of the task
        description (str): Optional description of the task
        status (TaskStatus): Current status of the task (pending or completed)
    """
    id: int
    title: str
    description: Optional[str] = ""
    status: TaskStatus = TaskStatus.PENDING

    def __post_init__(self):
        """Validate that title is not empty."""
        if not self.title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

    def mark_completed(self):
        """Mark the task as completed."""
        self.status = TaskStatus.COMPLETED

    def mark_pending(self):
        """Mark the task as pending."""
        self.status = TaskStatus.PENDING

    def update_details(self, new_title: str = None, new_description: str = None):
        """Update task details."""
        if new_title is not None:
            if not new_title.strip():
                raise ValueError("Task title cannot be empty or contain only whitespace")
            self.title = new_title

        if new_description is not None:
            self.description = new_description