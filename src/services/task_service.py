"""
Task Service for the Todo Console Application.

This module provides the business logic for task management operations:
- Adding tasks
- Retrieving all tasks
- Updating tasks
- Marking tasks as complete
- Deleting tasks
"""

from typing import Dict, List, Optional
from src.models.task import Task, TaskStatus
import uuid


class TaskService:
    """
    Service class that handles all business logic for task management.
    Manages in-memory storage of tasks using Python dict and list structures.
    """

    def __init__(self):
        """
        Initialize the TaskService with empty storage.
        Uses a dictionary to store tasks by ID for efficient lookup.
        """
        self._tasks_dict: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the system.

        Args:
            title (str): Required title of the task (cannot be empty)
            description (str): Optional description of the task

        Returns:
            Task: The newly created task with assigned ID and 'pending' status

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status=TaskStatus.PENDING
        )

        self._tasks_dict[self._next_id] = task
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the system.

        Returns:
            List[Task]: A list of all tasks, in order of creation
        """
        # Return tasks ordered by ID (which represents creation order)
        return sorted(self._tasks_dict.values(), key=lambda task: task.id)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The task if found, None otherwise
        """
        return self._tasks_dict.get(task_id)

    def update_task(self, task_id: int, new_title: Optional[str] = None,
                   new_description: Optional[str] = None) -> bool:
        """
        Update an existing task's title and/or description.

        Args:
            task_id (int): The ID of the task to update
            new_title (str, optional): New title for the task (if provided)
            new_description (str, optional): New description for the task (if provided)

        Returns:
            bool: True if the task was updated, False if the task ID was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Update fields if provided
        if new_title is not None:
            if not new_title.strip():
                raise ValueError("Task title cannot be empty or contain only whitespace")
            task.update_details(new_title=new_title, new_description=new_description)
        elif new_description is not None:
            task.update_details(new_description=new_description)

        return True

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id (int): The ID of the task to mark as complete

        Returns:
            bool: True if the task was marked complete, False if the task ID was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.mark_completed()
        return True

    def mark_task_pending(self, task_id: int) -> bool:
        """
        Mark a task as pending.

        Args:
            task_id (int): The ID of the task to mark as pending

        Returns:
            bool: True if the task was marked pending, False if the task ID was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.mark_pending()
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the system.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if the task ID was not found
        """
        if task_id in self._tasks_dict:
            del self._tasks_dict[task_id]
            return True
        return False

    def get_next_available_id(self) -> int:
        """
        Get the next available ID for task creation.

        Returns:
            int: The next available ID
        """
        # Find the highest used ID and add 1
        if not self._tasks_dict:
            return 1

        max_id = max(self._tasks_dict.keys()) if self._tasks_dict else 0
        return max_id + 1

    def get_task_count(self) -> int:
        """
        Get the total count of tasks in the system.

        Returns:
            int: The number of tasks currently in the system
        """
        return len(self._tasks_dict)