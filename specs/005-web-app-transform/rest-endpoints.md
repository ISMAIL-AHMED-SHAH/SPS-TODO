# REST API Endpoints Specification

**Feature**: API Contract Definition
**Created**: 2025-12-08
**Input**: Feature specification from `/specs/005-web-app-transform/spec.md`

## API Endpoints Overview

This specification defines the exact RESTful API contracts for the multi-user todo application. All endpoints require JWT authentication via the `Authorization: Bearer <token>` header.

### Security Requirements

- **Task Ownership Enforcement**: All API requests must verify that the requesting user owns the tasks being accessed.
- **Authentication**: All endpoints except user registration and login require valid JWT tokens.

## Required Endpoints

### 1. User-Specific Task Management

#### `GET /api/{user_id}/tasks`

**Purpose**: Retrieve all tasks for a specific user

**Authentication**: Required - `Authorization: Bearer <token>`

**Path Parameters**:
- `user_id` (integer): The ID of the user whose tasks to retrieve

**Request Body**: None

**Response**:
- `200 OK`: Successfully retrieved tasks
  - Body: Array of task objects
  - Example:
    ```json
    [
      {
        "id": 1,
        "user_id": 123,
        "title": "Complete project",
        "description": "Finish the todo app project",
        "completed": false,
        "created_at": "2023-01-01T10:00:00Z",
        "updated_at": "2023-01-01T10:00:00Z"
      }
    ]
    ```
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: User does not have access to tasks of another user
- `404 Not Found`: User with specified ID does not exist

#### `POST /api/{user_id}/tasks`

**Purpose**: Create a new task for a specific user

**Authentication**: Required - `Authorization: Bearer <token>`

**Path Parameters**:
- `user_id` (integer): The ID of the user for whom to create the task

**Request Body** (application/json):
- `title` (string, required): The title of the task
- `description` (string, optional): Additional details about the task
- `completed` (boolean, optional): Whether the task is initially completed (default: false)

**Response**:
- `201 Created`: Task successfully created
  - Body: Created task object with server-generated values
  - Example:
    ```json
    {
      "id": 1,
      "user_id": 123,
      "title": "Complete project",
      "description": "Finish the todo app project",
      "completed": false,
      "created_at": "2023-01-01T10:00:00Z",
      "updated_at": "2023-01-01T10:00:00Z"
    }
    ```
- `400 Bad Request`: Invalid request body or missing required fields
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: User does not have permission to create tasks for another user
- `404 Not Found`: User with specified ID does not exist

### 2. Specific Task Operations

#### `GET /api/{user_id}/tasks/{id}`

**Purpose**: Retrieve a specific task by ID for a specific user

**Authentication**: Required - `Authorization: Bearer <token>`

**Path Parameters**:
- `user_id` (integer): The ID of the user
- `id` (integer): The ID of the task

**Request Body**: None

**Response**:
- `200 OK`: Successfully retrieved the task
  - Body: Task object
  - Example:
    ```json
    {
      "id": 1,
      "user_id": 123,
      "title": "Complete project",
      "description": "Finish the todo app project",
      "completed": false,
      "created_at": "2023-01-01T10:00:00Z",
      "updated_at": "2023-01-01T10:00:00Z"
    }
    ```
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: User does not have access to the specified task
- `404 Not Found`: Task or user with specified IDs do not exist

#### `PUT /api/{user_id}/tasks/{id}`

**Purpose**: Update a specific task completely for a specific user

**Authentication**: Required - `Authorization: Bearer <token>`

**Path Parameters**:
- `user_id` (integer): The ID of the user
- `id` (integer): The ID of the task

**Request Body** (application/json):
- `title` (string, required): The title of the task
- `description` (string, optional): Additional details about the task
- `completed` (boolean, optional): Whether the task is completed

**Response**:
- `200 OK`: Task successfully updated
  - Body: Updated task object
  - Example:
    ```json
    {
      "id": 1,
      "user_id": 123,
      "title": "Complete project",
      "description": "Finish the todo app project",
      "completed": true,
      "created_at": "2023-01-01T10:00:00Z",
      "updated_at": "2023-01-01T12:00:00Z"
    }
    ```
- `400 Bad Request`: Invalid request body or missing required fields
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: User does not have permission to update the specified task
- `404 Not Found`: Task or user with specified IDs do not exist

#### `DELETE /api/{user_id}/tasks/{id}`

**Purpose**: Delete a specific task for a specific user

**Authentication**: Required - `Authorization: Bearer <token>`

**Path Parameters**:
- `user_id` (integer): The ID of the user
- `id` (integer): The ID of the task

**Request Body**: None

**Response**:
- `200 OK`: Task successfully deleted
  - Body: Empty
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: User does not have permission to delete the specified task
- `404 Not Found`: Task or user with specified IDs do not exist

### 3. Task Completion Toggle

#### `PATCH /api/{user_id}/tasks/{id}/complete`

**Purpose**: Toggle the completion status of a specific task

**Authentication**: Required - `Authorization: Bearer <token>`

**Path Parameters**:
- `user_id` (integer): The ID of the user
- `id` (integer): The ID of the task

**Request Body** (application/json):
- `completed` (boolean, required): The new completion status

**Response**:
- `200 OK`: Task completion status successfully updated
  - Body: Updated task object
  - Example:
    ```json
    {
      "id": 1,
      "user_id": 123,
      "title": "Complete project",
      "description": "Finish the todo app project",
      "completed": true,
      "created_at": "2023-01-01T10:00:00Z",
      "updated_at": "2023-01-01T12:00:00Z"
    }
    ```
- `400 Bad Request`: Invalid request body or missing required fields
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: User does not have permission to update the specified task
- `404 Not Found`: Task or user with specified IDs do not exist

## Common Response Headers

- `Content-Type`: application/json
- `X-RateLimit-Limit`: Request limit per time window
- `X-RateLimit-Remaining`: Remaining requests in current time window
- `X-RateLimit-Reset`: Time when rate limit resets

## Error Response Format

All error responses (4xx, 5xx) follow this format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": "Additional error details if applicable"
  }
}
```

## Security and Validation Requirements

1. **JWT Token Validation**: All authenticated endpoints must validate the JWT token format and expiration
2. **User ID Matching**: The `user_id` in the path must match the user ID in the JWT token
3. **Task Ownership**: All operations must verify the requesting user owns the task being modified
4. **Input Validation**: All input fields must be validated according to data type and length requirements