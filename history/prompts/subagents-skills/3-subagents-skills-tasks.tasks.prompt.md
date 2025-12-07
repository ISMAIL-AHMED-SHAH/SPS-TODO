---
id: 3
title: Subagents Skills Tasks
stage: tasks
date: 2025-12-06
surface: agent
model: Qwen
feature: subagents-skills
branch: 004-subagents-skills
user: user
command: "$ARGUMENTS"
labels: [tasks, subagents, skills, todo-cli]
links:
  spec: https://github.com/user/evolutionary-todo/blob/main/specs/004-subagents-skills/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/004-subagents-skills/tasks.md
tests:
 - specs/004-subagents-skills/tasks.md
---

## Prompt

$ARGUMENTS

## Response snapshot

# Tasks: Subagents and Skills for Todo CLI

**Input**: Design documents from `/specs/004-subagents-skills/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requests automatic PHR/ADR generation and testing/validation assistance, so test tasks are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan in src/models/, src/services/, src/cli/, src/lib/, src/agents/, src/skills/
- [ ] T002 [P] Install required dependencies: typer, pydantic, pytest, anthropic, uv in pyproject.toml/requirements.txt
- [ ] T003 Configure project for Claude API integration in src/lib/config.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create base Subagent model in src/models/subagent.py
- [ ] T005 Create base Skill model in src/models/skill.py
- [ ] T006 Create base PHR model in src/models/phr.py
- [ ] T007 Create base ADR model in src/models/adr.py
- [ ] T008 [P] Implement base agent interface in src/agents/base_agent.py
- [ ] T009 [P] Implement base skill interface in src/skills/base_skill.py
- [ ] T010 Implement abstract AI client in src/lib/ai_client.py
- [ ] T011 Create subagent manager service in src/services/subagent_manager.py
- [ ] T012 Create skill registry service in src/services/skill_registry.py
- [ ] T013 Create PHR generator service in src/services/phr_generator.py
- [ ] T014 Create ADR generator service in src/services/adr_generator.py
- [ ] T015 Create CLI commands module in src/cli/subagent_commands.py
- [ ] T016 Add subagent integration to existing CLI in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Subagent System Design (Priority: P1) 🎯 MVP

**Goal**: Implement the core subagent system that allows developers to use specialized subagents (Spec, Code, QA/Testing, Doc, RAG) to handle different aspects of development.

**Independent Test**: The subagent system can be tested independently by creating a simple task for each subagent and verifying that it processes the request appropriately. Each subagent should demonstrate clear domain expertise and produce expected outputs.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US1] Contract test for subagent execution endpoint in tests/contract/test_subagent_api.py
- [ ] T018 [P] [US1] Integration test for basic subagent workflow in tests/integration/test_subagent_workflow.py

### Implementation for User Story 1

- [ ] T019 [P] [US1] Implement spec agent in src/agents/spec_agent.py
- [ ] T020 [P] [US1] Implement code agent in src/agents/code_agent.py
- [ ] T021 [P] [US1] Implement QA/testing agent in src/agents/qa_agent.py
- [ ] T022 [P] [US1] Implement doc agent in src/agents/doc_agent.py
- [ ] T023 [P] [US1] Implement RAG agent in src/agents/rag_agent.py
- [ ] T024 [US1] Implement spec refinement skill in src/skills/spec_refinement_skill.py
- [ ] T025 [US1] Implement code generation skill in src/skills/code_generation_skill.py
- [ ] T026 [US1] Implement testing skill in src/skills/testing_skill.py
- [ ] T027 [US1] Implement documentation skill in src/skills/documentation_skill.py
- [ ] T028 [US1] Register all agents and skills with the manager and registry services
- [ ] T029 [US1] Implement CLI command for subagent execution in src/cli/subagent_commands.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Skill Integration (Priority: P2)

**Goal**: Implement specialized skills with defined inputs, outputs, and behaviors for each subagent, allowing project maintainers to understand and extend capabilities systematically.

**Independent Test**: Each skill can be tested independently by providing specific inputs and verifying the expected outputs and behaviors. Skills should operate consistently regardless of the broader system context.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US2] Unit test for skill validation in tests/unit/test_skill_validation.py
- [ ] T031 [P] [US2] Integration test for skill execution in tests/integration/test_skill_execution.py

### Implementation for User Story 2

- [ ] T032 [P] [US2] Implement skill validation logic in src/skills/base_skill.py
- [ ] T033 [US2] Add input/output validation to all existing skills
- [ ] T034 [US2] Implement skill behavior execution in src/skills/base_skill.py
- [ ] T035 [US2] Add skill registration interface in src/services/skill_registry.py
- [ ] T036 [US2] Implement skill configuration loading from YAML in src/lib/config.py
- [ ] T037 [US2] Update CLI to support skill-specific parameters in src/cli/subagent_commands.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - PHR/ADR Generation Assistance (Priority: P3)

**Goal**: Implement automatic assistance with creating PHRs and ADRs to maintain proper documentation and governance practices without manual overhead.

**Independent Test**: The PHR/ADR generation functionality can be tested independently by triggering a documented development activity and verifying that appropriate records are automatically created with correct metadata and content.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US3] Unit test for PHR generation in tests/unit/test_phr_generator.py
- [ ] T039 [P] [US3] Unit test for ADR generation in tests/unit/test_adr_generator.py
- [ ] T040 [US3] Integration test for automatic PHR/ADR creation in tests/integration/test_phr_adr_generation.py

### Implementation for User Story 3

- [ ] T041 [US3] Implement PHR generation logic in src/services/phr_generator.py
- [ ] T042 [US3] Implement ADR generation logic in src/services/adr_generator.py
- [ ] T043 [US3] Add PHR/ADR triggers to subagent execution in src/services/subagent_manager.py
- [ ] T044 [US3] Implement PHR file creation and formatting in src/services/phr_generator.py
- [ ] T045 [US3] Implement ADR file creation and formatting in src/services/adr_generator.py
- [ ] T046 [US3] Add PHR/ADR generation to CLI commands in src/cli/subagent_commands.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - UV Environment Management (Priority: P3)

**Goal**: Implement UV environment management to ensure consistent development environments and reduce setup time.

**Independent Test**: The environment management functionality can be tested by requesting environment setup with specific dependencies and verifying that the environment is configured correctly with all required packages.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T047 [P] [US4] Unit test for UV environment creation in tests/unit/test_uv_environment.py
- [ ] T048 [US4] Integration test for UV dependency management in tests/integration/test_uv_management.py

### Implementation for User Story 4

- [ ] T049 [US4] Create UV environment management service in src/services/uv_environment_service.py
- [ ] T050 [US4] Implement UV virtual environment creation in src/services/uv_environment_service.py
- [ ] T051 [US4] Implement dependency installation via UV in src/services/uv_environment_service.py
- [ ] T052 [US4] Add UV environment commands to CLI in src/cli/subagent_commands.py
- [ ] T053 [US4] Integrate UV management with code agent in src/agents/code_agent.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Integration with Todo CLI Project (Priority: P2)

**Goal**: Implement seamless integration with the existing Todo CLI project structure so users can leverage intelligent modules without disrupting current workflows.

**Independent Test**: The integration can be tested by performing common Todo CLI operations and verifying that subagents assist in the background without interfering with primary functionality.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T054 [P] [US5] Integration test for CLI subagent commands in tests/integration/test_cli_integration.py
- [ ] T055 [US5] End-to-end test for subagent-assisted development in tests/integration/test_e2e_subagent_workflow.py

### Implementation for User Story 5

- [ ] T056 [US5] Add subagent commands to the main CLI interface in src/cli/main.py
- [ ] T057 [US5] Implement graceful error handling when subagents are unavailable in src/cli/subagent_commands.py
- [ ] T058 [US5] Add configuration option to enable/disable subagent assistance in src/lib/config.py
- [ ] T059 [US5] Update existing CLI commands to optionally use subagent assistance in src/cli/main.py
- [ ] T060 [US5] Create quickstart documentation for subagent usage in docs/quickstart-subagents.md

**Checkpoint**: All user stories should now be integrated and functional together

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T061 [P] Update documentation in docs/ and specs/004-subagents-skills/
- [ ] T062 Add comprehensive error handling across all services
- [ ] T063 Performance optimization for subagent responses
- [ ] T064 [P] Additional unit tests for edge cases in tests/unit/
- [ ] T065 Security hardening for API key management
- [ ] T066 Run quickstart.md validation to ensure all functionality works as documented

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds upon US1 skills
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May use US1/US2 components but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May use US1/US2 components but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - Integrates all previous stories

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
# Launch all agents for User Story 1 together:
Task: "Implement spec agent in src/agents/spec_agent.py"
Task: "Implement code agent in src/agents/code_agent.py"
Task: "Implement QA/testing agent in src/agents/qa_agent.py"
Task: "Implement doc agent in src/agents/doc_agent.py"
Task: "Implement RAG agent in src/agents/rag_agent.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Outcome

- ✅ Impact: Generated comprehensive task list with 66 specific tasks organized by user story priority, enabling independent implementation and testing of each feature
- 🧪 Tests: Included task-specific tests for each user story as requested in the feature specification
- 📁 Files: Created tasks.md with structured phases and parallel execution strategies
- 🔁 Next prompts: Ready for implementation phase with `/sp.implement`
- 🧠 Reflection: The task breakdown follows the constitution's principles and enables incremental delivery with clear checkpoints for validation.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Start implementing the setup phase tasks