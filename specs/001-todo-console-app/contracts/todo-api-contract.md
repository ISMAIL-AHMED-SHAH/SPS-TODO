# API Contract: Todo Console App

**Feature**: 001-todo-console-app  
**Date**: 2025-12-03  
**Status**: Draft  
**Version**: 1.0

## Overview

This document defines the contract for the in-memory Python Todo Console Application. It specifies the functional operations available to users through the console interface, including input parameters, output formats, and error handling.

## Operations

### 1. Add Task
- **Description**: Creates a new task with a title and optional description
- **Input**: 
  - title (string, required): The task title, must not be empty
  - description (string, optional): Optional task description
- **Output**: 
  - Success: Task object with assigned ID and "pending" status
  - Error: Error message if validation fails
- **Validation**:
  - Title must be non-empty string
  - Title and description must support Unicode characters
- **Error Handling**:
  - If title is empty: Return "Error: Task title cannot be empty" and remain in operation

### 2. List Tasks
- **Description**: Retrieves and displays all tasks in the system
- **Input**: None
- **Output**:
  - Success: Formatted table displaying all tasks with ID, Title, Description, and Status
  - If no tasks exist: Message indicating "No tasks found"
- **Formatting**: Uses the 'rich' library for table formatting with appropriate columns

### 3. Update Task
- **Description**: Updates an existing task's title and/or description
- **Input**:
  - id (integer, required): The ID of the task to update
  - new_title (string, required): The new task title
  - new_description (string, optional): The new task description
- **Output**:
  - Success: Updated task object
  - Error: Error message if task ID not found or validation fails
- **Validation**:
  - Task with given ID must exist
  - New title must be non-empty string
- **Error Handling**:
  - If ID not found: Return "Error: Task with ID [id] not found" and return to main menu
  - If title is empty: Return "Error: Task title cannot be empty" and remain in operation

### 4. Mark Complete
- **Description**: Changes a task's status from "pending" to "completed"
- **Input**:
  - id (integer, required): The ID of the task to mark complete
- **Output**:
  - Success: Confirmation message that task status has been updated
  - Error: Error message if task ID not found
- **Validation**:
  - Task with given ID must exist
  - Task status must be "pending" (for this operation)
- **Error Handling**:
  - If ID not found: Return "Error: Task with ID [id] not found" and return to main menu

### 5. Delete Task
- **Description**: Removes a task from the system
- **Input**:
  - id (integer, required): The ID of the task to delete
- **Output**:
  - Success: Confirmation message that task has been deleted
  - Error: Error message if task ID not found
- **Validation**:
  - Task with given ID must exist
- **Error Handling**:
  - If ID not found: Return "Error: Task with ID [id] not found" and return to main menu

## Data Schema

### Task Object
```json
{
  "id": {
    "type": "integer",
    "required": true,
    "description": "Auto-incremented unique identifier for the task"
  },
  "title": {
    "type": "string", 
    "required": true,
    "minLength": 1,
    "description": "The task title, cannot be empty"
  },
  "description": {
    "type": "string",
    "required": false,
    "default": "",
    "description": "Optional task description"
  },
  "status": {
    "type": "string",
    "required": true,
    "enum": ["pending", "completed"],
    "default": "pending",
    "description": "Current status of the task"
  }
}
```

## Error Models

### Validation Error
```json
{
  "error": {
    "type": "string",
    "description": "Description of the validation error"
  },
  "code": {
    "type": "string",
    "description": "Error code"
  }
}
```

### Not Found Error
```json
{
  "error": {
    "type": "string",
    "description": "Resource not found error message"
  },
  "code": {
    "type": "string",
    "description": "Error code"
  }
}
```

## Response Format

All operations return structured responses following these patterns:

### Success Response
```
Status: Success
Data: [Operation-specific response data]
```

### Error Response
```
Status: Error
Error: [Error message]
```

## Error Codes

- `VALIDATION_ERROR`: Input validation failed
- `NOT_FOUND`: Requested resource not found
- `INVALID_INPUT`: Malformed input provided