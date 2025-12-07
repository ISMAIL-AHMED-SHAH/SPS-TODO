# Tasks: Todo Console Application

**Feature**: 001-todo-console-app | **Date**: 2025-12-03 | **Spec**: [link to spec.md]

## Summary

This tasks file implements the Todo Console Application feature. The implementation creates a command-line todo list application with in-memory Python task management using rich library formatting to support console operations.

The tasks are organized by user story with the highest priority story first (US1), followed by lower priority stories. Each story can be implemented and tested independently.

## Dependencies

- User Story 2 (View All Tasks) depends on User Story 1 (Add New Tasks) for basic functionality to exist
- User Story 3 (Update and Manage Tasks) depends on User Story 1 (Add New Tasks) for tasks to exist to manage

## Parallel Execution Examples

- [P] tasks can be worked on in parallel since they target different files/components
- Model, service, and CLI components can be developed in parallel after foundational setup
- Unit tests can be written in parallel with implementation components

## Implementation Strategy

- Follow MVP approach: Implement US1 first to get basic functionality (add tasks)
- Add US2 functionality (view tasks) to allow users to see what they've added
- Complete US3 functionality (update, complete, delete tasks) for full CRUD operations
- Implement error handling and validation throughout

---

## Phase 1: Setup

_Setup project structure and dependencies_

- [X] T001 Create src/ directory structure with models/, services/, cli/ subdirectories
- [X] T002 Create tests/ directory structure with unit/, integration/, contract/ subdirectories
- [X] T003 [P] Create __init__.py files in all package directories
- [X] T004 Create requirements.txt with 'rich' library dependency
- [X] T005 Install required dependencies using pip

---

## Phase 2: Foundational Components

_Base components needed by multiple user stories_

- [X] T006 Create Task model in src/models/task.py with id, title, description, status attributes
- [X] T007 Create TaskService in src/services/task_service.py with in-memory storage
- [X] T008 Initialize in-memory storage using Python dict/list in TaskService
- [X] T009 Implement auto-incremented ID generation in TaskService
- [X] T010 Create basic CLI interface skeleton in src/cli/cli_interface.py
- [X] T011 Implement main application loop in src/todo_app.py

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

_As a user, I want to add new tasks to my todo list so that I can track what I need to do. The system should allow me to enter a required title and an optional description for each task._

**Why this priority**: This is foundational functionality that enables all other operations. Without the ability to add tasks, the entire system has no value.

**Independent Test**: Can add a new task with a title and description, verify it appears in the task list, and confirm other operations can be performed on it.

**Acceptance Scenarios**:
1. **Given** I am at the main menu, **When** I select "1. Add Task" and enter a title, **Then** a new task is created with that title and shows as "pending"
2. **Given** I am adding a task, **When** I enter both a title and description, **Then** the task is created with both values stored correctly
3. **Given** I am adding a task, **When** I try to add a task without a title, **Then** I receive an error message and the task is not created

- [X] T012 [US1] Implement add_task function in TaskService with proper validation
- [X] T013 [US1] Create add task CLI handler in src/cli/cli_interface.py
- [X] T014 [US1] Add "Add Task" option (option 1) to main menu in src/todo_app.py
- [X] T015 [US1] Implement title validation to ensure non-empty string in TaskService
- [X] T016 [US1] Add error handling for invalid inputs in CLI handler
- [X] T017 [US1] [P] Implement rich-formatted prompts for add task in CLI
- [X] T018 [US1] [P] Test add task with title only (acceptance scenario 1)
- [X] T019 [US1] [P] Test add task with title and description (acceptance scenario 2)
- [X] T020 [US1] [P] Test validation when title is empty (acceptance scenario 3)

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

_As a user, I want to see all my tasks so that I can understand what I need to do and track my progress. The system should display all tasks in a formatted list with their status._

**Why this priority**: Users need to see their tasks to make informed decisions about which ones to update or mark as complete.

**Independent Test**: Can view all tasks that have been added, with proper formatting showing their status and details.

**Acceptance Scenarios**:
1. **Given** I have added several tasks, **When** I select "2. List Tasks", **Then** all tasks are displayed in a formatted list with proper styling using 'rich' library
2. **Given** I have no tasks, **When** I select "2. List Tasks", **Then** a message indicates there are no tasks to display

- [X] T021 [US2] Implement get_all_tasks function in TaskService
- [X] T022 [US2] Create formatted display function using rich library in CLI interface
- [X] T023 [US2] Add "List Tasks" option (option 2) to main menu in src/todo_app.py
- [X] T024 [US2] Handle empty task list case with appropriate message
- [X] T025 [US2] [P] Format task list as table using rich library with ID, Title, Description, Status
- [X] T026 [US2] [P] Test displaying tasks when tasks exist (acceptance scenario 1)
- [X] T027 [US2] [P] Test displaying appropriate message when no tasks exist (acceptance scenario 2)

---

## Phase 5: User Story 3 - Update and Manage Tasks (Priority: P3)

_As a user, I want to update my tasks and manage their status so that I can keep my todo list current and mark tasks as completed. This includes updating titles/descriptions and marking tasks as complete._

**Why this priority**: This allows users to maintain their todo list over time and track completion.

**Independent Test**: Can update task details and mark tasks as complete, with changes persisting in the system.

**Acceptance Scenarios**:
1. **Given** I have a task, **When** I select "3. Update Task" and enter a valid task ID with new details, **Then** the task is updated with the new information
2. **Given** I have a pending task, **When** I select "4. Mark Complete" and enter the task ID, **Then** the task status changes to "completed"
3. **Given** I have a task, **When** I select "5. Delete Task" and enter the task ID, **Then** the task is removed from the system with confirmation
4. **Given** I am performing any task operation (update, complete, delete), **When** I enter an invalid task ID, **Then** a clear error message is displayed and I am returned to the main menu

- [X] T028 [US3] Implement update_task function in TaskService with validation
- [X] T029 [US3] Implement mark_complete function in TaskService
- [X] T030 [US3] Implement delete_task function in TaskService with confirmation
- [X] T031 [US3] Create update task CLI handler in src/cli/cli_interface.py
- [X] T032 [US3] Create mark complete CLI handler in src/cli/cli_interface.py
- [X] T033 [US3] Create delete task CLI handler in src/cli/cli_interface.py
- [X] T034 [US3] Add "Update Task" option (option 3) to main menu in src/todo_app.py
- [X] T035 [US3] Add "Mark Complete" option (option 4) to main menu in src/todo_app.py
- [X] T036 [US3] Add "Delete Task" option (option 5) to main menu in src/todo_app.py
- [X] T037 [US3] Implement task ID validation across all management functions
- [X] T038 [US3] [P] Add clear error messaging for invalid task IDs
- [X] T039 [US3] [P] Test update task functionality with valid task ID
- [X] T040 [US3] [P] Test mark complete functionality on pending task
- [X] T041 [US3] [P] Test delete task functionality with confirmation
- [X] T042 [US3] [P] Test error handling with invalid task IDs

---

## Phase 6: Polish & Cross-Cutting Concerns

_Final touches and error handling enhancements_

- [X] T043 Implement main menu with "6. Exit" option in src/todo_app.py
- [X] T044 Add proper error handling for all user inputs
- [X] T045 Ensure all CLI output uses rich library for formatting as required
- [X] T046 Implement proper validation for Unicode characters in titles/descriptions
- [X] T047 Add comprehensive unit tests for Task model
- [X] T048 Add unit tests for TaskService functions
- [X] T049 Add integration tests for main application flow
- [X] T050 Create README with application usage instructions
- [X] T051 Document the in-memory only limitation in appropriate places
- [X] T052 Ensure application loops continuously until user selects exit