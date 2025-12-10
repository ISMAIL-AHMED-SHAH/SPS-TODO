---

description: "Task list template for feature implementation"
---

# Tasks: Full-Stack Todo Web Application

**Input**: Design documents from `/specs/005-web-app-transform/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Constitution Alignment)

**Purpose**: Project initialization and basic structure following monorepo organization principles

- [x] T001 Create repository structure with frontend/ and backend/ directories
- [x] T002 [P] Initialize frontend/Next.js project with package.json
- [x] T003 [P] Initialize backend/FastAPI project with requirements.txt
- [x] T004 Create docker-compose.yml with services for frontend, backend, and database
- [x] T005 Create .env.example with required environment variables
- [x] T006 Set up basic directory structures for both frontend and backend

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T007 Setup database schema and migrations framework with Neon PostgreSQL
- [x] T008 [P] Implement authentication/authorization framework with Better Auth (JWT)
- [x] T009 [P] Setup API routing and middleware structure in FastAPI backend
- [x] T010 Create base models/entities that all stories depend on using SQLModel
- [x] T011 Configure error handling and logging infrastructure
- [x] T012 Setup environment configuration management for JWT secrets
- [x] T013 [P] Setup frontend/Next.js project with Tailwind CSS
- [x] T014 Implement database connection pooling for PostgreSQL
- [x] T015 Create base authentication middleware to verify JWT tokens
- [x] T016 [P] Implement CORS configuration in FastAPI

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Multi-User Todo Management (Priority: P1) 🎯 MVP

**Goal**: Enable registered users to manage tasks through a web interface with full CRUD capabilities

**Independent Test**: Can be fully tested by creating, reading, updating, and deleting tasks in a web interface by a single user without requiring other features before it provides value.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T017 [P] [US1] Contract test for GET /api/{user_id}/tasks endpoint in backend/tests/contract/test_tasks_api.py
- [x] T018 [P] [US1] Contract test for POST /api/{user_id}/tasks endpoint in backend/tests/contract/test_tasks_api.py
- [x] T019 [P] [US1] Contract test for PUT /api/{user_id}/tasks/{id} endpoint in backend/tests/contract/test_tasks_api.py
- [x] T020 [P] [US1] Contract test for DELETE /api/{user_id}/tasks/{id} endpoint in backend/tests/contract/test_tasks_api.py
- [x] T021 [P] [US1] Contract test for PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/tests/contract/test_tasks_api.py

### Implementation for User Story 1

- [x] T022 [P] [US1] Create Task model in backend/src/models/task.py using SQLModel
- [x] T023 [P] [US1] Create TaskService in backend/src/services/task_service.py
- [x] T024 [US1] Implement GET /api/{user_id}/tasks endpoint in backend/src/api/task_routes.py with JWT verification and user isolation
- [x] T025 [US1] Implement POST /api/{user_id}/tasks endpoint in backend/src/api/task_routes.py with JWT verification and user isolation
- [x] T026 [US1] Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/src/api/task_routes.py with JWT verification and user isolation
- [x] T027 [US1] Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/src/api/task_routes.py with JWT verification and user isolation
- [x] T028 [US1] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/src/api/task_routes.py with JWT verification and user isolation
- [x] T029 [US1] Create TaskList component in frontend/src/components/TaskList.tsx
- [x] T030 [US1] Create TaskForm component in frontend/src/components/TaskForm.tsx
- [x] T031 [US1] Create TaskDetail component in frontend/src/components/TaskDetail.tsx
- [x] T032 [US1] Create tasks API service in frontend/src/services/tasks.ts to handle API calls
- [x] T033 [US1] Create /tasks page in frontend/src/app/tasks/page.tsx
- [x] T034 [US1] Add task ownership validation to API endpoints for user isolation
- [x] T035 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - User Authentication (Priority: P2)

**Goal**: Enable visitors to sign up and sign in securely so they can have their own private task list that's separate from other users

**Independent Test**: Can be fully tested by a user signing up, signing in, and signing out with a session that persists appropriately.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚟️

- [x] T036 [P] [US2] Contract test for user registration endpoint in backend/tests/contract/test_auth_api.py
- [x] T037 [P] [US2] Contract test for user login endpoint in backend/tests/contract/test_auth_api.py
- [x] T038 [P] [US2] Contract test for user logout endpoint in backend/tests/contract/test_auth_api.py
- [x] T039 [P] [US2] Integration test for complete authentication flow in backend/tests/integration/test_auth_flow.py

### Implementation for User Story 2

- [x] T040 [P] [US2] Create User model in backend/src/models/user.py using SQLModel
- [x] T041 [US2] Implement user registration endpoint in backend/src/api/auth_routes.py
- [x] T042 [US2] Implement user login endpoint in backend/src/api/auth_routes.py with JWT token generation
- [x] T043 [US2] Implement user logout endpoint in backend/src/api/auth_routes.py
- [x] T044 [US2] Implement password hashing and verification in backend/src/services/auth_service.py
- [x] T045 [US2] Create authentication API service in frontend/src/services/auth.ts
- [x] T046 [US2] Create signup page in frontend/src/app/signup/page.tsx
- [x] T047 [US2] Create signin page in frontend/src/app/signin/page.tsx
- [x] T048 [US2] Create AuthButton component in frontend/src/components/AuthButton.tsx
- [x] T049 [US2] Implement JWT token storage and retrieval in frontend
- [x] T050 [US2] Create session management utility in frontend/src/utils/session.ts
- [x] T051 [US2] Integrate Better Auth in frontend as specified in constitution
- [x] T052 [US2] Integrate Better Auth in backend as specified in constitution
- [x] T053 [US2] Add user validation to task creation endpoints
- [x] T054 [US2] Integrate with User Story 1 components (if needed)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Task Sharing and Collaboration (Priority: P3)

**Goal**: Enable users with shared responsibilities to collaborate on tasks with other users so they can work together on common goals

**Independent Test**: Can be fully tested by two users sharing a task and both being able to view and modify it.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T055 [P] [US3] Contract test for sharing a task endpoint in backend/tests/contract/test_share_api.py
- [x] T056 [P] [US3] Integration test for task sharing between users in backend/tests/integration/test_task_sharing.py

### Implementation for User Story 3

- [x] T057 [P] [US3] Create TaskCollaborator model in backend/src/models/task_collaborator.py using SQLModel
- [x] T058 [US3] Implement task sharing endpoint in backend/src/api/task_routes.py
- [x] T059 [US3] Update Task model to support sharing functionality
- [x] T060 [US3] Create task sharing service in backend/src/services/task_sharing_service.py
- [x] T061 [US3] Create ShareTask component in frontend/src/components/ShareTask.tsx
- [x] T062 [US3] Add sharing functionality to TaskDetail component
- [x] T063 [US3] Update tasks API service to handle shared tasks
- [x] T064 [US3] Update authorization logic to allow shared task access

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T065 [P] Update README.md to reflect the new web application
- [x] T066 Code cleanup and refactoring
- [x] T067 Performance optimization across all stories
- [x] T068 [P] Additional unit tests (if requested) in tests/unit/
- [x] T069 Enhanced security hardening with proper JWT validation
- [x] T070 Run quickstart.md validation
- [x] T071 Docker-compose setup for containerized deployment
- [x] T072 Add rate limiting to API endpoints
- [x] T073 Add comprehensive error handling in frontend
- [x] T074 Implement responsive design for mobile/tabs
- [x] T075 Add accessibility features according to WCAG standards
- [x] T076 Set up automated testing pipeline

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for GET /api/{user_id}/tasks endpoint in backend/tests/contract/test_tasks_api.py"
Task: "Contract test for POST /api/{user_id}/tasks endpoint in backend/tests/contract/test_tasks_api.py"
Task: "Contract test for PUT /api/{user_id}/tasks/{id} endpoint in backend/tests/contract/test_tasks_api.py"
Task: "Contract test for DELETE /api/{user_id}/tasks/{id} endpoint in backend/tests/contract/test_tasks_api.py"
Task: "Contract test for PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/tests/contract/test_tasks_api.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in backend/src/models/task.py using SQLModel"
Task: "Create TaskService in backend/src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Constitution Compliance Notes

- [x] **Spec-Driven Development**: Each task references corresponding spec elements
- [x] **Full-Stack Integration**: Tasks consider both frontend and backend components
- [x] **Multi-User Security & Authentication**: All API tasks include JWT verification
- [x] **Test-First Development**: Test tasks appear before implementation tasks
- [x] **Performance & Scalability**: Tasks consider efficient database queries and API responses
- [x] **Monorepo Organization**: Tasks follow proper directory structure (frontend/, backend/, etc.)

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- Ensure task implementation follows the tech stack requirements from the constitution