"""
Integration tests for the Todo Console Application main flow.

This module tests the integration between different components:
- Task model, TaskService, and CLI interface
- Full user workflows from adding tasks to viewing, updating, and deleting them
"""

import pytest
from unittest.mock import Mock, patch
from io import StringIO
from src.models.task import Task, TaskStatus
from src.services.task_service import TaskService
from src.cli.cli_interface import CLIInterface


class TestMainApplicationFlow:
    """Test suite for the main application flow."""

    def test_full_crud_workflow(self):
        """Test the complete CRUD workflow: Add, View, Update, Mark Complete, Delete."""
        # Initialize CLI interface (which includes TaskService)
        cli = CLIInterface()
        
        # Step 1: Add a task
        task = cli.task_service.add_task(title="Complete project proposal", description="Need to finish the project proposal by end of week")
        assert task.title == "Complete project proposal"
        assert task.description == "Need to finish the project proposal by end of week"
        assert task.status == TaskStatus.PENDING
        
        # Step 2: View all tasks
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].title == "Complete project proposal"
        
        # Step 3: Update the task
        update_success = cli.task_service.update_task(
            task_id=task.id,
            new_title="Revised project proposal",
            new_description="Revise and complete the project proposal by Friday"
        )
        assert update_success is True
        
        # Verify update worked
        updated_task = cli.task_service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.title == "Revised project proposal"
        assert updated_task.description == "Revise and complete the project proposal by Friday"
        
        # Step 4: Mark task as complete
        complete_success = cli.task_service.mark_task_complete(task.id)
        assert complete_success is True
        
        # Verify task is complete
        completed_task = cli.task_service.get_task_by_id(task.id)
        assert completed_task is not None
        assert completed_task.status == TaskStatus.COMPLETED
        
        # Step 5: Delete the task
        delete_success = cli.task_service.delete_task(task.id)
        assert delete_success is True
        
        # Verify task is deleted
        all_tasks_after_delete = cli.task_service.get_all_tasks()
        assert len(all_tasks_after_delete) == 0
        deleted_task = cli.task_service.get_task_by_id(task.id)
        assert deleted_task is None

    def test_multiple_tasks_workflow(self):
        """Test working with multiple tasks."""
        cli = CLIInterface()
        
        # Add multiple tasks
        task1 = cli.task_service.add_task(title="Buy groceries", description="Milk, eggs, bread")
        task2 = cli.task_service.add_task(title="Finish report", description="Complete the monthly report")
        task3 = cli.task_service.add_task(title="Call dentist", description="Schedule appointment")
        
        # Verify all tasks exist
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 3
        titles = [task.title for task in all_tasks]
        assert "Buy groceries" in titles
        assert "Finish report" in titles
        assert "Call dentist" in titles
        
        # Mark middle task as complete
        cli.task_service.mark_task_complete(task2.id)
        updated_task2 = cli.task_service.get_task_by_id(task2.id)
        assert updated_task2 is not None
        assert updated_task2.status == TaskStatus.COMPLETED
        
        # Update the first task
        cli.task_service.update_task(task1.id, new_description="Milk, eggs, bread, fruits")
        updated_task1 = cli.task_service.get_task_by_id(task1.id)
        assert updated_task1 is not None
        assert updated_task1.description == "Milk, eggs, bread, fruits"
        
        # Delete the third task
        cli.task_service.delete_task(task3.id)
        remaining_tasks = cli.task_service.get_all_tasks()
        assert len(remaining_tasks) == 2

    def test_error_handling_workflow(self):
        """Test error handling in the main workflow."""
        cli = CLIInterface()
        
        # Attempt to get non-existent task
        non_existent_task = cli.task_service.get_task_by_id(999)
        assert non_existent_task is None
        
        # Attempt to update non-existent task
        update_success = cli.task_service.update_task(999, new_title="New title")
        assert update_success is False
        
        # Attempt to mark non-existent task as complete
        complete_success = cli.task_service.mark_task_complete(999)
        assert complete_success is False
        
        # Attempt to delete non-existent task
        delete_success = cli.task_service.delete_task(999)
        assert delete_success is False
        
        # Verify no tasks were added due to errors
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 0

    def test_task_validation_workflow(self):
        """Test validation in the main workflow."""
        cli = CLIInterface()
        
        # Attempt to add task with empty title
        with pytest.raises(ValueError):
            cli.task_service.add_task(title="", description="This should fail")
        
        # Verify no task was added
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 0
        
        # Attempt to add task with whitespace-only title
        with pytest.raises(ValueError):
            cli.task_service.add_task(title="   ", description="This should also fail")
        
        # Verify no task was added
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 0
        
        # Successfully add a task
        task = cli.task_service.add_task(title="Valid task", description="This should work")
        assert task.title == "Valid task"
        
        # Attempt to update with empty title
        with pytest.raises(ValueError):
            cli.task_service.update_task(task.id, new_title="")
        
        # Verify original title remains
        unchanged_task = cli.task_service.get_task_by_id(task.id)
        assert unchanged_task is not None
        assert unchanged_task.title == "Valid task"

    def test_mixed_unicode_character_workflow(self):
        """Test the workflow with Unicode characters."""
        cli = CLIInterface()
        
        # Add task with Unicode characters
        unicode_title = "Tâche à faire: café, résumé"
        unicode_description = "Naïve cooperation: résumé, naïveté, coöperate"
        
        task = cli.task_service.add_task(title=unicode_title, description=unicode_description)
        assert task.title == unicode_title
        assert task.description == unicode_description
        
        # Retrieve the task
        retrieved_task = cli.task_service.get_task_by_id(task.id)
        assert retrieved_task is not None
        assert retrieved_task.title == unicode_title
        assert retrieved_task.description == unicode_description
        
        # Update the task with different Unicode content
        new_unicode_title = "Nouveau: résumé et naïve"
        new_unicode_description = "Mise à jour de résumé avec naïveté"
        
        update_success = cli.task_service.update_task(
            task.id,
            new_title=new_unicode_title,
            new_description=new_unicode_description
        )
        assert update_success is True
        
        # Verify the update
        updated_task = cli.task_service.get_task_by_id(task.id)
        assert updated_task is not None
        assert updated_task.title == new_unicode_title
        assert updated_task.description == new_unicode_description
        
        # Mark as complete
        complete_success = cli.task_service.mark_task_complete(task.id)
        assert complete_success is True
        
        completed_task = cli.task_service.get_task_by_id(task.id)
        assert completed_task is not None
        assert completed_task.status == TaskStatus.COMPLETED
        
        # Delete the task
        delete_success = cli.task_service.delete_task(task.id)
        assert delete_success is True
        
        # Verify deletion
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 0

    def test_task_ordering_workflow(self):
        """Test that tasks are returned in the correct order."""
        cli = CLIInterface()
        
        # Add tasks in sequence
        task1 = cli.task_service.add_task(title="First task", description="Added first")
        task2 = cli.task_service.add_task(title="Second task", description="Added second")
        task3 = cli.task_service.add_task(title="Third task", description="Added third")
        
        # Get all tasks - they should be in order of ID (creation order)
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 3
        assert all_tasks[0].id == 1
        assert all_tasks[1].id == 2
        assert all_tasks[2].id == 3
        assert all_tasks[0].title == "First task"
        assert all_tasks[1].title == "Second task"
        assert all_tasks[2].title == "Third task"
        
        # Delete middle task
        cli.task_service.delete_task(task2.id)
        
        # Get all tasks again - should still be in order
        remaining_tasks = cli.task_service.get_all_tasks()
        assert len(remaining_tasks) == 2
        assert remaining_tasks[0].id == 1
        assert remaining_tasks[1].id == 3

    def test_empty_state_workflow(self):
        """Test behavior when there are no tasks."""
        cli = CLIInterface()
        
        # Initially, no tasks
        all_tasks = cli.task_service.get_all_tasks()
        assert len(all_tasks) == 0
        
        # Try to get a task by non-existent ID
        non_existent_task = cli.task_service.get_task_by_id(1)
        assert non_existent_task is None
        
        # Operations on non-existent tasks should handle gracefully
        update_result = cli.task_service.update_task(1, new_title="New title")
        assert update_result is False
        
        complete_result = cli.task_service.mark_task_complete(1)
        assert complete_result is False
        
        delete_result = cli.task_service.delete_task(1)
        assert delete_result is False