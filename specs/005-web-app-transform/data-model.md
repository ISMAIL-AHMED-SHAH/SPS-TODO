# Data Model: Full-Stack Todo Web Application

**Feature**: 005-web-app-transform | **Date**: 2025-12-08

## Overview

This document defines the data models for the Full-Stack Todo Web Application based on the feature specification and constitution requirements.

## Entity: User

Represents a registered user of the system with authentication credentials.

**Fields**:
- `id` (Integer): Primary key, unique identifier for each user
- `email` (String): Unique email address for user identification and login
- `password_hash` (String): Securely hashed password using industry-standard algorithm
- `created_at` (DateTime): Timestamp when the user account was created
- `updated_at` (DateTime): Timestamp when the user account was last updated

**Constraints**:
- `email` must be unique across all users
- `email` field must not be null
- Unique index on `email` for efficient lookups

## Entity: Task

Represents a todo task in the system.

**Fields**:
- `id` (Integer): Primary key, unique identifier for each task
- `user_id` (Integer): Foreign key linking the task to its owner (the user)
- `title` (String): Title of the task, limited to 255 characters (required field)
- `description` (String, Optional): Optional detailed description of the task, up to 1000 characters
- `completed` (Boolean): Whether the task is completed (default: False)
- `created_at` (DateTime): Timestamp when the task was created
- `updated_at` (DateTime): Timestamp when the task was last modified

**Constraints**:
- `user_id` must reference a valid user in the User table
- `title` must not be null
- `title` length must not exceed 255 characters
- `description` length must not exceed 1000 characters
- Index on `user_id` for efficient queries of user-specific tasks

## Relationships

### User to Task Relationship
- **Relationship Type**: One-to-Many (One user can have many tasks)
- **Implementation**: The `user_id` foreign key in the Task table references the `id` in the User table
- **Behavior**: When a user is deleted, all their tasks should be deleted as well (cascade delete)

## Validation Rules from Requirements

### User Validation
- Email format must be validated using standard email format
- Passwords must be properly hashed (not stored in plain text)
- Email must be unique across the entire user base

### Task Validation
- Title must not be empty or null
- `user_id` must reference an existing user
- Maximum length constraints must be enforced
- Completed field defaults to `false` when creating new tasks

## State Transitions

### Task State Transitions
- Task starts in "incomplete" state when created
- Task can transition to "completed" state when user marks it as done
- Task can transition back to "incomplete" state if user changes completion status

## Indexing Strategy

### User Table
- Primary key index on `id` (automatic)
- Unique index on `email` for efficient authentication lookups

### Task Table
- Primary key index on `id` (automatic)
- Index on `user_id` for efficient queries of user-specific tasks
- Composite index on `(user_id, completed)` for efficient queries that filter by both user and completion status
- Index on `created_at` for chronological sorting of tasks

## API Validation

All API endpoints interacting with these models must validate:
- Required fields are present
- Field values meet constraints (length, format, etc.)
- Relationship constraints are satisfied (e.g., referenced user exists)
- User can only modify their own tasks (except for explicitly shared tasks)