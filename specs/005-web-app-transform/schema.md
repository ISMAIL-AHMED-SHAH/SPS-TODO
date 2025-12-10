# Database Schema Specification

**Feature**: Data Model Definition
**Created**: 2025-12-08
**Input**: Feature specification from `/specs/005-web-app-transform/spec.md`

## Database Overview

The application will use Neon Serverless PostgreSQL as the primary database, with SQLModel as the ORM for database interactions. The schema includes tables for users and tasks with appropriate relationships and constraints.

## SQLModel Schemas

### User Model

The `User` model represents registered users of the application. This model will be primarily managed by Better Auth but needs to be defined for proper integration with our task system.

```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class User(SQLModel, table=True):
    """
    Represents a registered user in the system
    """
    id: int = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    password_hash: str  # Hashed password stored securely
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

**Fields**:
- `id`: Primary key, unique identifier for each user
- `email`: Unique email address for user identification and login
- `password_hash`: Securely hashed password using industry-standard algorithm
- `created_at`: Timestamp when the user account was created
- `updated_at`: Timestamp when the user account was last updated

**Constraints**:
- `email` must be unique across all users
- `email` field must not be null
- Unique index on `email` for efficient lookups

### Task Model

The `Task` model represents individual todo items in the system.

```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional

class Task(SQLModel, table=True):
    """
    Represents a todo task in the system
    """
    id: int = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)  # Foreign key to User
    title: str = Field(max_length=255)  # Title of the task
    description: Optional[str] = Field(default=None, max_length=1000)  # Optional description
    completed: bool = Field(default=False)  # Whether the task is completed
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to the User who owns this task
    user: "User" = Relationship(back_populates="tasks")
```

**Fields**:
- `id`: Primary key, unique identifier for each task
- `user_id`: Foreign key linking the task to its owner (the user)
- `title`: Title of the task, limited to 255 characters (required field)
- `description`: Optional detailed description of the task, up to 1000 characters
- `completed`: Boolean indicating whether the task is completed (default: False)
- `created_at`: Timestamp when the task was created
- `updated_at`: Timestamp when the task was last modified

**Constraints**:
- `user_id` must reference a valid user in the `users` table
- `title` must not be null
- `title` length must not exceed 255 characters
- `description` length must not exceed 1000 characters
- Index on `user_id` for efficient queries of user-specific tasks
- Index on `completed` for efficient filtering of completed/incomplete tasks
- Foreign key constraint ensures referential integrity

## Database Relationships

### User to Task Relationship
- **Relationship Type**: One-to-Many (One user can have many tasks)
- **Implementation**: The `user_id` foreign key in the Task table references the `id` in the User table
- **Behavior**: When a user is deleted, all their tasks should be deleted as well (cascade delete)

## Data Validation Requirements

### User Table
- Email format must be validated using standard email format
- Passwords must be properly hashed (not stored in plain text)
- Email must be unique across the entire user base

### Task Table
- Title must not be empty or null
- `user_id` must reference an existing user
- Maximum length constraints must be enforced
- Completed field defaults to `false` when creating new tasks

## Indexing Strategy

### User Table
- Primary key index on `id` (automatic)
- Unique index on `email` for efficient authentication lookups

### Task Table
- Primary key index on `id` (automatic)
- Index on `user_id` for efficient queries of user-specific tasks
- Composite index on `(user_id, completed)` for efficient queries that filter by both user and completion status
- Index on `created_at` for chronological sorting of tasks

## Migration Considerations

The schema must be designed with future changes in mind:
- Use appropriate data types that can accommodate growth
- Include `created_at` and `updated_at` timestamps for audit purposes
- Design relationships with referential integrity constraints
- Plan for indexes that can be added later if performance requires it