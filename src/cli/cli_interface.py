"""
CLI Interface for the Todo Console Application.

This module provides the command-line interface for interacting with the todo application.
It handles user input, displays menus and results using the rich library for formatting.
"""

from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from src.services.task_service import TaskService
from src.models.task import Task, TaskStatus


class CLIInterface:
    """
    Command-Line Interface class that manages user interactions with the todo application.
    Uses the rich library for enhanced formatting and presentation.
    """

    def __init__(self):
        """
        Initialize the CLI interface with necessary services and console.
        """
        self.task_service = TaskService()
        self.console = Console()

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        self.console.print("="*60, style="bold blue")
        self.console.print("Todo Console Application", style="bold blue")
        self.console.print("="*60, style="bold blue")
        self.console.print("1. Add Task")
        self.console.print("2. List Tasks")
        self.console.print("3. Update Task")
        self.console.print("4. Mark Complete")
        self.console.print("5. Delete Task")
        self.console.print("6. Exit")
        self.console.print("="*60, style="bold blue")

    def get_user_choice(self):
        """
        Get the user's menu choice.

        Returns:
            User's selected menu option
        """
        try:
            choice = Prompt.ask("Choose an option", choices=["1", "2", "3", "4", "5", "6"])
            return choice
        except KeyboardInterrupt:
            self.console.print("\n[bold red]Operation cancelled by user[/bold red]")
            return "6"  # Return 6 to exit gracefully

    def add_task_prompt(self):
        """
        Prompt user for task details and add the task.
        """
        self.console.rule("[bold green]Add New Task[/bold green]")

        try:
            title = Prompt.ask("Enter task title [red]*[/red]")
            if not title.strip():
                self.console.print("[red]Error: Task title cannot be empty[/red]")
                return

            description = Prompt.ask("Enter task description [grey](optional)[/grey]", default="")

            task = self.task_service.add_task(title=title, description=description)
            self.console.print(f"[green]Task added successfully![/green] (ID: {task.id})")

        except ValueError as e:
            self.console.print(f"[red]Error adding task: {str(e)}[/red]")
        except Exception as e:
            self.console.print(f"[red]Unexpected error adding task: {str(e)}[/red]")

    def display_all_tasks(self):
        """
        Display all tasks in a formatted table using rich.
        """
        self.console.rule("[bold green]All Tasks[/bold green]")

        tasks = self.task_service.get_all_tasks()

        if not tasks:
            self.console.print("[yellow]No tasks found. Add some tasks first![/yellow]")
            return

        table = Table(title="Todo List")
        table.add_column("ID", style="dim", width=5)
        table.add_column("Title", min_width=15)
        table.add_column("Description", min_width=20)
        table.add_column("Status", justify="center")

        for task in tasks:
            status_style = "green" if task.status == TaskStatus.COMPLETED else "yellow"
            table.add_row(
                str(task.id),
                task.title,
                task.description if task.description else "[italic grey]None[/italic grey]",
                f"[{status_style}]{task.status.value}[/{status_style}]"
            )

        self.console.print(table)

    def update_task_prompt(self):
        """
        Prompt user for task ID and new details to update a task.
        """
        self.console.rule("[bold green]Update Task[/bold green]")

        try:
            task_id_str = Prompt.ask("Enter task ID to update")
            task_id = int(task_id_str)

            # Check if task exists
            existing_task = self.task_service.get_task_by_id(task_id)
            if existing_task is None:
                self.console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
                return

            # Get new details
            new_title = Prompt.ask(f"Enter new title (current: '{existing_task.title}')", default="<NO_CHANGE>")
            new_description = Prompt.ask(f"Enter new description (current: '{existing_task.description}')", default="<NO_CHANGE>")

            # Only update if user provided new values
            update_occurred = False
            new_title_value = None
            new_description_value = None

            if new_title != "<NO_CHANGE>":
                if not new_title.strip():
                    self.console.print("[red]Error: Task title cannot be empty[/red]")
                    return
                new_title_value = new_title
                update_occurred = True

            if new_description != "<NO_CHANGE>":
                new_description_value = new_description
                update_occurred = True

            # Update the task if changes were specified
            if update_occurred:
                success = self.task_service.update_task(task_id, new_title=new_title_value, new_description=new_description_value)
                if not success:
                    self.console.print(f"[red]Error: Failed to update task {task_id}[/red]")

            if update_occurred:
                self.console.print(f"[green]Task {task_id} updated successfully![/green]")
            else:
                self.console.print("[yellow]No changes were made to the task[/yellow]")

        except ValueError:
            self.console.print("[red]Error: Please enter a valid task ID (number)[/red]")
        except Exception as e:
            self.console.print(f"[red]Error updating task: {str(e)}[/red]")

    def mark_complete_prompt(self):
        """
        Prompt user for task ID to mark as complete.
        """
        self.console.rule("[bold green]Mark Task Complete[/bold green]")

        try:
            task_id_str = Prompt.ask("Enter task ID to mark complete")
            task_id = int(task_id_str)

            success = self.task_service.mark_task_complete(task_id)
            if success:
                self.console.print(f"[green]Task {task_id} marked as complete![/green]")
            else:
                self.console.print(f"[red]Error: Task with ID {task_id} not found[/red]")

        except ValueError:
            self.console.print("[red]Error: Please enter a valid task ID (number)[/red]")
        except Exception as e:
            self.console.print(f"[red]Error marking task complete: {str(e)}[/red]")

    def delete_task_prompt(self):
        """
        Prompt user for task ID to delete.
        """
        self.console.rule("[bold green]Delete Task[/bold green]")

        try:
            task_id_str = Prompt.ask("Enter task ID to delete")
            task_id = int(task_id_str)

            # Confirm deletion
            existing_task = self.task_service.get_task_by_id(task_id)
            if existing_task is None:
                self.console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
                return

            confirm = Prompt.ask(f"Are you sure you want to delete task '{existing_task.title}'? (y/N)", choices=["y", "n"], default="n")
            if confirm.lower() == 'y':
                success = self.task_service.delete_task(task_id)
                if success:
                    self.console.print(f"[green]Task {task_id} deleted successfully![/green]")
                else:
                    self.console.print(f"[red]Error deleting task {task_id}[/red]")
            else:
                self.console.print("[yellow]Deletion cancelled[/yellow]")

        except ValueError:
            self.console.print("[red]Error: Please enter a valid task ID (number)[/red]")
        except Exception as e:
            self.console.print(f"[red]Error deleting task: {str(e)}[/red]")

    def run_application_loop(self):
        """
        Main application loop that continues until user chooses to exit.
        """
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task_prompt()
            elif choice == "2":
                self.display_all_tasks()
            elif choice == "3":
                self.update_task_prompt()
            elif choice == "4":
                self.mark_complete_prompt()
            elif choice == "5":
                self.delete_task_prompt()
            elif choice == "6":
                self.console.print("[bold blue]Exiting Todo Console Application. Goodbye![/bold blue]")
                break
            else:
                self.console.print("[red]Invalid option. Please choose a number from the menu.[/red]")

            # Pause to allow user to read messages before showing menu again
            self.console.input("\nPress [bold]ENTER[/bold] to continue...")