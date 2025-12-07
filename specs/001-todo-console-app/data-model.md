# Data Model: Todo Console App

**Feature**: 001-todo-console-app  
**Date**: 2025-12-03  
**Status**: Draft

## Overview

This document defines the data model for the in-memory Python Todo Console Application. It details the structure of the primary entity (Task) and its attributes, relationships, and constraints.

## Primary Entity: Task

### Attributes
- **id** (integer, required, auto-incremented)
  - Unique identifier for the task
  - Auto-assigned sequentially starting from 1
  - Used for all CRUD operations to identify specific tasks

- **title** (string, required)
  - Required title for the task
  - Cannot be empty or null
  - Maximum length: No specific limit (constrained by console display capabilities)
  - Must support Unicode characters for internationalization

- **description** (string, optional)
  - Optional description field for additional task details
  - Can be empty or null
  - Maximum length: No specific limit (constrained by console display capabilities)
  - Must support Unicode characters for internationalization

- **status** (enum, required, default: "pending")
  - Current status of the task
  - Possible values: "pending", "completed"
  - "pending" - Task has not been completed yet
  - "completed" - Task has been marked as finished

### Example Representation
```
Task = {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "status": "pending"
}
```

## Entity Relationships

### Dependencies
The Task entity has no dependencies on other entities. It is self-contained with all necessary attributes.

### Containment
- Tasks are contained in a collection (list/dict) within the application's in-memory storage
- No parent or child relationships defined in this phase

## Validation Rules

### Required Fields
- `title` must be provided and non-empty when creating a new task
- `id` is auto-generated and required for all operations
- `status` has a default value ("pending") but can be updated

### Constraints
- `title` must not be empty or contain only whitespace
- `id` must be a positive integer
- `status` must be one of the allowed values: "pending", "completed"
- `id` values must be unique within the application

### Data Types
- `id`: integer
- `title`: string
- `description`: string (nullable)
- `status`: enum (string with restricted values)

## State Transitions

### Task Status Transitions
- From "pending" to "completed" via mark complete operation
- No backward transitions in this phase (completed tasks remain completed)

## Business Rules

### Creation Rules
1. When a new task is created, it must have a valid title
2. The system assigns the next available ID automatically
3. The initial status is "pending"

### Update Rules
1. Any field except ID can be updated
2. Title must remain non-empty after updates
3. Status can be changed from "pending" to "completed" or vice versa

### Deletion Rules
1. Tasks can be deleted by ID
2. After deletion, the ID may or may not be reused (implementation dependent)

## Storage Model

### In-Memory Representation
- Tasks will be stored in Python data structures (list and/or dictionary)
- List to maintain order of creation
- Dictionary with ID as key for efficient lookup by ID
- All storage is volatile (in-memory only, no persistence)

### Collection Structure Example
```
# Dictionary mapping task IDs to Task objects
{
    1: {"id": 1, "title": "Buy groceries", "description": "Milk, bread, eggs", "status": "pending"},
    2: {"id": 2, "title": "Walk the dog", "description": "", "status": "completed"},
    3: {"id": 3, "title": "Write report", "description": "Quarterly report for team", "status": "pending"}
}
```