# Quickstart Guide: Todo Console App

**Feature**: 001-todo-console-app  
**Date**: 2025-12-03  
**Status**: Draft

## Overview

This guide provides instructions for quickly setting up and running the in-memory Python Todo Console Application. The application allows users to manage their tasks from the command line with a menu-driven interface.

## Prerequisites

- Python 3.10 or higher installed
- Terminal or command line access (Command Prompt, PowerShell, Terminal, or Console)

## Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Set Up Virtual Environment
First, you'll need to create a virtual environment using the setup scripts:

**On Unix-like systems (Linux/macOS):**
```bash
# Navigate to the project root
cd <project-root>

# Run the setup script
./setup/setup.sh
# Or alternatively with Python directly:
python setup/setup.py
```

**On Windows:**
```cmd
# Navigate to the project root
cd <project-root>

# Run the setup script
setup\setup.bat
# Or alternatively with Python directly:
python setup/setup.py
```

## Running the Application

### 1. Activate the Virtual Environment
Before running the application, activate the virtual environment:

**On Unix-like systems:**
```bash
source scripts/activate_env.sh
# or if the above doesn't exist:
source venv/bin/activate
```

**On Windows:**
```cmd
scripts\activate_env.bat
# or if the above doesn't exist:
venv\Scripts\activate
```

### 2. Run the Application
```bash
python src/todo_app.py
```

## Using the Application

Once the application is running, you'll see a menu with the following options:

```
Todo Console Application
========================
1. Add Task
2. List Tasks
3. Update Task
4. Mark Complete
5. Delete Task
6. Exit
Choose an option:
```

### Adding a Task
1. Select option `1` to add a new task
2. Enter the task title when prompted (required)
3. Optionally enter a task description when prompted (optional)
4. The task will be added with "pending" status and assigned an ID

### Listing All Tasks
1. Select option `2` to view all tasks
2. All tasks will be displayed in a formatted table using the rich library
3. The table will show ID, Title, Description, and Status for each task

### Updating a Task
1. Select option `3` to update a task
2. Enter the task ID when prompted (must be a valid ID of an existing task)
3. Enter the new title and description when prompted
4. The task will be updated with the new information

### Marking a Task as Complete
1. Select option `4` to mark a task as complete
2. Enter the task ID when prompted (must be a valid ID of an existing pending task)
3. The task status will be changed to "completed"

### Deleting a Task
1. Select option `5` to delete a task
2. Enter the task ID when prompted (must be a valid ID of an existing task)
3. Confirm the deletion when prompted
4. The task will be removed from the system

### Exiting the Application
1. Select option `6` to exit the application
2. The application will terminate

## Important Notes

- All data is stored in-memory only and will be lost when the application exits
- Task IDs are auto-incremented integers starting from 1
- Invalid inputs will result in error messages and return to the main menu
- The application uses the rich library for formatted output, which provides color and style to the console display