"""
Unit tests for the TaskService in the Todo Console Application.

This module tests the TaskService and its functionality including:
- Adding tasks with valid and invalid data
- Retrieving all tasks
- Retrieving specific tasks by ID
- Updating tasks
- Marking tasks as complete or pending
- Deleting tasks
- Managing task IDs
"""

import pytest
from src.services.task_service import TaskService
from src.models.task import Task, TaskStatus


class TestTaskService:
    """Test suite for the TaskService."""

    def test_initially_empty_task_list(self):
        """Test that the TaskService starts with no tasks."""
        service = TaskService()
        
        all_tasks = service.get_all_tasks()
        
        assert len(all_tasks) == 0

    def test_add_task_creates_new_task(self):
        """Test that adding a task creates a new task with correct properties."""
        service = TaskService()
        
        task = service.add_task(title="Test task", description="Test description")
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == TaskStatus.PENDING

    def test_add_task_assigns_sequential_ids(self):
        """Test that tasks get sequential IDs."""
        service = TaskService()
        
        task1 = service.add_task(title="Task 1", description="Description 1")
        task2 = service.add_task(title="Task 2", description="Description 2")
        
        assert task1.id == 1
        assert task2.id == 2

    def test_add_task_fails_with_empty_title(self):
        """Test that adding a task with empty title raises ValueError."""
        service = TaskService()
        
        with pytest.raises(ValueError) as exc_info:
            service.add_task(title="", description="Test description")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_add_task_fails_with_whitespace_only_title(self):
        """Test that adding a task with whitespace-only title raises ValueError."""
        service = TaskService()
        
        with pytest.raises(ValueError) as exc_info:
            service.add_task(title="   ", description="Test description")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_get_all_tasks_returns_added_tasks(self):
        """Test that get_all_tasks returns all previously added tasks."""
        service = TaskService()
        service.add_task(title="Task 1", description="Description 1")
        service.add_task(title="Task 2", description="Description 2")
        
        tasks = service.get_all_tasks()
        
        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

    def test_get_all_tasks_returns_empty_list_when_no_tasks(self):
        """Test that get_all_tasks returns an empty list when no tasks exist."""
        service = TaskService()
        
        tasks = service.get_all_tasks()
        
        assert len(tasks) == 0

    def test_get_task_by_id_returns_correct_task(self):
        """Test that getting a task by ID returns the correct task."""
        service = TaskService()
        added_task = service.add_task(title="Test task", description="Test description")
        
        retrieved_task = service.get_task_by_id(added_task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.description == added_task.description
        assert retrieved_task.status == added_task.status

    def test_get_task_by_id_returns_none_for_invalid_id(self):
        """Test that getting a task by invalid ID returns None."""
        service = TaskService()
        
        retrieved_task = service.get_task_by_id(999)
        
        assert retrieved_task is None

    def test_update_task_updates_title_and_description(self):
        """Test that updating a task updates its title and description."""
        service = TaskService()
        original_task = service.add_task(title="Original title", description="Original description")
        
        success = service.update_task(original_task.id, new_title="Updated title", new_description="Updated description")
        
        assert success is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Updated description"

    def test_update_task_updates_only_title(self):
        """Test that updating a task can update only the title."""
        service = TaskService()
        original_task = service.add_task(title="Original title", description="Original description")
        
        success = service.update_task(original_task.id, new_title="Updated title")
        
        assert success is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Original description"  # Should remain unchanged

    def test_update_task_updates_only_description(self):
        """Test that updating a task can update only the description."""
        service = TaskService()
        original_task = service.add_task(title="Original title", description="Original description")
        
        success = service.update_task(original_task.id, new_description="Updated description")
        
        assert success is True
        updated_task = service.get_task_by_id(original_task.id)
        assert updated_task is not None
        assert updated_task.title == "Original title"  # Should remain unchanged
        assert updated_task.description == "Updated description"

    def test_update_task_returns_false_for_invalid_id(self):
        """Test that updating a task with an invalid ID returns False."""
        service = TaskService()
        
        success = service.update_task(999, new_title="New title")
        
        assert success is False

    def test_update_task_fails_with_empty_title(self):
        """Test that updating a task with an empty title raises ValueError."""
        service = TaskService()
        original_task = service.add_task(title="Original title", description="Original description")
        
        with pytest.raises(ValueError) as exc_info:
            service.update_task(original_task.id, new_title="")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_update_task_fails_with_whitespace_only_title(self):
        """Test that updating a task with a whitespace-only title raises ValueError."""
        service = TaskService()
        original_task = service.add_task(title="Original title", description="Original description")
        
        with pytest.raises(ValueError) as exc_info:
            service.update_task(original_task.id, new_title="   ")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_mark_task_complete_sets_status_to_completed(self):
        """Test that marking a task as complete sets its status to completed."""
        service = TaskService()
        task = service.add_task(title="Test task", description="Test description")
        assert task.status == TaskStatus.PENDING
        
        success = service.mark_task_complete(task.id)
        
        assert success is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.status == TaskStatus.COMPLETED

    def test_mark_task_complete_returns_false_for_invalid_id(self):
        """Test that marking a nonexistent task as complete returns False."""
        service = TaskService()
        
        success = service.mark_task_complete(999)
        
        assert success is False

    def test_mark_task_pending_sets_status_to_pending(self):
        """Test that marking a task as pending sets its status to pending."""
        service = TaskService()
        task = service.add_task(title="Test task", description="Test description")
        # First mark as complete
        service.mark_task_complete(task.id)
        assert task.status == TaskStatus.COMPLETED
        
        success = service.mark_task_pending(task.id)
        
        assert success is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.status == TaskStatus.PENDING

    def test_mark_task_pending_returns_false_for_invalid_id(self):
        """Test that marking a nonexistent task as pending returns False."""
        service = TaskService()
        
        success = service.mark_task_pending(999)
        
        assert success is False

    def test_delete_task_removes_task(self):
        """Test that deleting a task removes it from the service."""
        service = TaskService()
        task = service.add_task(title="Test task", description="Test description")
        
        success = service.delete_task(task.id)
        
        assert success is True
        retrieved_task = service.get_task_by_id(task.id)
        assert retrieved_task is None

    def test_delete_task_returns_false_for_invalid_id(self):
        """Test that deleting a nonexistent task returns False."""
        service = TaskService()
        
        success = service.delete_task(999)
        
        assert success is False

    def test_get_next_available_id_after_adding_tasks(self):
        """Test that get_next_available_id returns the expected next ID."""
        service = TaskService()
        service.add_task(title="Task 1", description="Description 1")
        service.add_task(title="Task 2", description="Description 2")
        
        next_id = service.get_next_available_id()
        
        assert next_id == 3

    def test_get_next_available_id_for_empty_service(self):
        """Test that get_next_available_id returns 1 for an empty service."""
        service = TaskService()
        
        next_id = service.get_next_available_id()
        
        assert next_id == 1

    def test_get_task_count_returns_correct_count(self):
        """Test that get_task_count returns the correct number of tasks."""
        service = TaskService()
        service.add_task(title="Task 1", description="Description 1")
        service.add_task(title="Task 2", description="Description 2")
        
        count = service.get_task_count()
        
        assert count == 2

    def test_get_task_count_returns_zero_when_empty(self):
        """Test that get_task_count returns 0 when no tasks exist."""
        service = TaskService()
        
        count = service.get_task_count()
        
        assert count == 0

    def test_unicode_characters_in_task_operations(self):
        """Test that the TaskService handles Unicode characters correctly."""
        service = TaskService()
        unicode_title = "Tâche à faire avec caractères spéciaux: café, naïve"
        unicode_description = "Café, résumé, naïve, coöperate, naïveté, naïf"
        
        # Add task with Unicode
        task = service.add_task(title=unicode_title, description=unicode_description)
        
        # Retrieve and verify
        retrieved_task = service.get_task_by_id(task.id)
        assert retrieved_task is not None
        assert retrieved_task.title == unicode_title
        assert retrieved_task.description == unicode_description
        
        # Update task with different Unicode content
        new_unicode_title = "Nouvelle tâche: résumé, naïve"
        service.update_task(task.id, new_title=new_unicode_title)
        
        updated_task = service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.title == new_unicode_title