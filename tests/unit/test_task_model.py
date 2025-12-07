"""
Unit tests for the Task model in the Todo Console Application.

This module tests the Task model and its functionality including:
- Task creation with valid data
- Task status changes
- Task detail updates
- Validation of inputs
"""

import pytest
from src.models.task import Task, TaskStatus


class TestTaskModel:
    """Test suite for the Task model."""

    def test_create_task_with_valid_data(self):
        """Test that a task can be created with valid data."""
        task = Task(id=1, title="Test task", description="Test description", status=TaskStatus.PENDING)
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == TaskStatus.PENDING

    def test_create_task_without_description_defaults_to_empty(self):
        """Test that a task without description defaults to empty string."""
        task = Task(id=1, title="Test task", status=TaskStatus.PENDING)
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.status == TaskStatus.PENDING

    def test_create_task_defaults_status_to_pending(self):
        """Test that a task without explicit status defaults to pending."""
        task = Task(id=1, title="Test task")
        
        assert task.id == 1
        assert task.title == "Test task"
        assert task.status == TaskStatus.PENDING

    def test_create_task_fails_with_empty_title(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError) as exc_info:
            Task(id=1, title="", description="Test description")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_create_task_fails_with_whitespace_only_title(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError) as exc_info:
            Task(id=1, title="   ", description="Test description")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_mark_completed_changes_status(self):
        """Test that marking a task as completed changes its status."""
        task = Task(id=1, title="Test task", status=TaskStatus.PENDING)
        
        task.mark_completed()
        
        assert task.status == TaskStatus.COMPLETED

    def test_mark_pending_changes_status(self):
        """Test that marking a task as pending changes its status."""
        task = Task(id=1, title="Test task", status=TaskStatus.COMPLETED)
        
        task.mark_pending()
        
        assert task.status == TaskStatus.PENDING

    def test_update_details_updates_title(self):
        """Test that updating task details updates the title."""
        task = Task(id=1, title="Original title", description="Original description")
        
        task.update_details(new_title="New title")
        
        assert task.title == "New title"
        assert task.description == "Original description"

    def test_update_details_updates_description(self):
        """Test that updating task details updates the description."""
        task = Task(id=1, title="Test title", description="Original description")
        
        task.update_details(new_description="New description")
        
        assert task.title == "Test title"
        assert task.description == "New description"

    def test_update_details_updates_both_fields(self):
        """Test that updating task details updates both title and description."""
        task = Task(id=1, title="Original title", description="Original description")
        
        task.update_details(new_title="New title", new_description="New description")
        
        assert task.title == "New title"
        assert task.description == "New description"

    def test_update_details_rejects_empty_title(self):
        """Test that updating with empty title raises ValueError."""
        task = Task(id=1, title="Original title", description="Original description")
        
        with pytest.raises(ValueError) as exc_info:
            task.update_details(new_title="")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_update_details_rejects_whitespace_only_title(self):
        """Test that updating with whitespace-only title raises ValueError."""
        task = Task(id=1, title="Original title", description="Original description")
        
        with pytest.raises(ValueError) as exc_info:
            task.update_details(new_title="   ")
        
        assert "Task title cannot be empty or contain only whitespace" in str(exc_info.value)

    def test_unicode_characters_in_title_and_description(self):
        """Test that the task model properly handles Unicode characters."""
        unicode_title = "Tâche à faire avec caractères spéciaux: café, naïve"
        unicode_description = "Café, résumé, naïve, coöperate, naïveté, naïf"
        
        task = Task(id=1, title=unicode_title, description=unicode_description)
        
        assert task.title == unicode_title
        assert task.description == unicode_description

    def test_long_titles_and_descriptions(self):
        """Test that the task model handles long strings."""
        long_title = "A" * 500
        long_description = "B" * 1000
        
        task = Task(id=1, title=long_title, description=long_description)
        
        assert task.title == long_title
        assert task.description == long_description