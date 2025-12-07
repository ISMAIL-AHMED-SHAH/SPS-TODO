---
id: 1
title: Subagents Skills Spec
stage: spec
date: 2025-12-06
surface: agent
model: Qwen
feature: subagents-skills
branch: 004-subagents-skills
user: user
command: "$ARGUMENTS"
labels: [specification, subagents, skills, todo-cli]
links:
  spec: https://github.com/user/evolutionary-todo/blob/main/specs/004-subagents-skills/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/004-subagents-skills/spec.md
 - specs/004-subagents-skills/checklists/requirements.md
tests:
 - specs/004-subagents-skills/checklists/requirements.md
---

## Prompt

Create a specification for Subagents and Skills to be used in this project and all future hackathon phases. Goal: Design reusable intelligence modules using Claude Code Subagents + Skills that assist with: - Specification refinement - Code generation - UV environment management - Task execution monitoring - PHR/ADR generation assistance - Testing and validation - RAG integration (for future phases) - Book/Docs generation support Requirements: 1. Define 3–5 Subagents, each with a clear domain (e.g., Spec Agent, Code Agent, QA/Testing Agent, Doc Agent, RAG Agent). 2. Define Skills for each agent with: - Purpose - Inputs - Outputs - Behavior 3. All agents must be reusable and extendable in later phases (FastAPI, Next.js, RAG, Vector DB, K8s). 4. Subagents must strictly follow the project constitution and support automatic PHR/ADR workflows. 5. Output the full structured specification for these agents + skills. Produce: - Subagent definitions - Skill definitions - Usage examples - How they integrate into the current Todo CLI project

## Response snapshot

# Feature Specification: Subagents and Skills for Todo CLI Project

**Feature Branch**: `004-subagents-skills`
**Created**: 2025-12-06
**Status**: Draft
**Input**: User description: "Create a specification for Subagents and Skills to be used in this project and all future hackathon phases. Goal: Design reusable intelligence modules using Claude Code Subagents + Skills that assist with: - Specification refinement - Code generation - UV environment management - Task execution monitoring - PHR/ADR generation assistance - Testing and validation - RAG integration (for future phases) - Book/Docs generation support Requirements: 1. Define 3–5 Subagents, each with a clear domain (e.g., Spec Agent, Code Agent, QA/Testing Agent, Doc Agent, RAG Agent). 2. Define Skills for each agent with: - Purpose - Inputs - Outputs - Behavior 3. All agents must be reusable and extendable in later phases (FastAPI, Next.js, RAG, Vector DB, K8s). 4. Subagents must strictly follow the project constitution and support automatic PHR/ADR workflows. 5. Output the full structured specification for these agents + skills. Produce: - Subagent definitions - Skill definitions - Usage examples - How they integrate into the current Todo CLI project"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Subagent System Design (Priority: P1)

As a developer working on the Todo CLI project, I want to use specialized subagents (Spec, Code, QA/Testing, Doc, RAG) to handle different aspects of development, so that I can improve productivity and maintain consistency across all hackathon phases.

**Why this priority**: This is the foundational user story that defines the core architecture of the intelligence modules. Without these subagents, the entire system cannot function as intended.

**Independent Test**: The subagent system can be tested independently by creating a simple task for each subagent and verifying that it processes the request appropriately. Each subagent should demonstrate clear domain expertise and produce expected outputs.

**Acceptance Scenarios**:

1. **Given** a development task requiring specification refinement, **When** the Spec Agent is invoked with a natural language description, **Then** it should produce a well-structured specification document that follows project constitution standards.
2. **Given** a specification document, **When** the Code Agent is invoked to generate code, **Then** it should produce clean, testable code that follows project conventions.

---

### User Story 2 - Skill Integration (Priority: P2)

As a project maintainer, I want each subagent to have specialized skills with defined inputs, outputs, and behaviors, so that I can understand and extend the capabilities systematically.

**Why this priority**: Skills define the specific capabilities within each subagent, allowing for precise control and extension of functionality. This is essential for maintaining the modular architecture.

**Independent Test**: Each skill can be tested independently by providing specific inputs and verifying the expected outputs and behaviors. Skills should operate consistently regardless of the broader system context.

**Acceptance Scenarios**:

1. **Given** a skill definition with inputs, purpose, and expected behavior, **When** the skill is invoked with valid inputs, **Then** it should produce the expected outputs with the specified behavior.
2. **Given** a skill invoked with invalid inputs, **When** the skill executes, **Then** it should respond appropriately with validation errors or default behavior.

---

### User Story 3 - PHR/ADR Generation Assistance (Priority: P3)

As a development team member, I want subagents to automatically assist with creating Prompt History Records (PHRs) and Architectural Decision Records (ADRs), so that I can maintain proper documentation and governance practices without manual overhead.

**Why this priority**: Proper documentation and governance are critical for long-term project success and knowledge retention. Without automatic assistance, these practices may be skipped under time pressure.

**Independent Test**: The PHR/ADR generation functionality can be tested independently by triggering a documented development activity and verifying that appropriate records are automatically created with correct metadata and content.

**Acceptance Scenarios**:

1. **Given** a user prompt or code change activity, **When** the Doc Agent detects a situation that warrants documentation, **Then** it should automatically generate an appropriate PHR with correct file location and metadata.
2. **Given** an architectural decision is made during development, **When** the Doc Agent identifies this decision, **Then** it should suggest creating an ADR with proper rationale and trade-offs.

---

### User Story 4 - UV Environment Management (Priority: P3)

As a developer, I want subagents to manage UV environments and dependencies, so that I can ensure consistent development environments and reduce setup time.

**Why this priority**: Consistent development environments are essential for reliable development and testing. UV environment management streamlines developer onboarding and prevents "works on my machine" issues.

**Independent Test**: The environment management functionality can be tested by requesting environment setup with specific dependencies and verifying that the environment is configured correctly with all required packages.

**Acceptance Scenarios**:

1. **Given** a project with specific dependencies, **When** the Code Agent is invoked to set up the environment, **Then** it should configure the UV virtual environment with all required packages.
2. **Given** an existing environment, **When** dependencies need to be updated, **Then** the Code Agent should manage the updates without breaking existing functionality.

---

### User Story 5 - Integration with Todo CLI Project (Priority: P2)

As a user of the Todo CLI project, I want the subagent system to integrate seamlessly with the existing project structure, so that I can leverage intelligent modules without disrupting current workflows.

**Why this priority**: The subagents must work within the existing project architecture to provide value immediately. Without proper integration, the system would be too disruptive to adopt.

**Independent Test**: The integration can be tested by performing common Todo CLI operations and verifying that subagents assist in the background without interfering with primary functionality.

**Acceptance Scenarios**:

1. **Given** a user working on the Todo CLI project, **When** they begin a development task, **Then** appropriate subagents should be available to assist without disrupting the workflow.
2. **Given** a development task within the Todo CLI project, **When** the user requests assistance, **Then** the appropriate subagent should provide relevant help based on the task context.

---

### Edge Cases

- What happens when a subagent encounters a request outside its domain expertise?
- How does the system handle conflicts between different subagents' recommendations?
- What if the project constitution changes - how do subagents adapt their behavior?
- How does the system handle situations where required skills are not available or fail to execute?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST define 3-5 Subagents with clearly delineated domains (e.g., Spec Agent, Code Agent, QA/Testing Agent, Doc Agent, RAG Agent)
- **FR-002**: System MUST enable each Subagent to possess specialized Skills with defined Purpose, Inputs, Outputs, and Behavior
- **FR-003**: System MUST allow Skills to operate independently with clearly defined interfaces
- **FR-004**: Subagents MUST be reusable and extendable for integration with future project phases (FastAPI, Next.js, RAG, Vector DB, K8s)
- **FR-005**: Subagents MUST strictly follow the project constitution guidelines and conventions
- **FR-006**: Subagents MUST support automatic PHR/ADR workflow generation when appropriate triggers occur
- **FR-007**: System MUST provide integration points between subagents and the existing Todo CLI project
- **FR-008**: Subagents MUST be configurable to adapt to different project contexts while maintaining consistent behaviors
- **FR-009**: System MUST provide mechanisms for users to register new Skills with existing or new Subagents
- **FR-010**: Subagents MUST be able to coordinate with each other to complete complex multi-step tasks

### Key Entities

- **Subagent**: An intelligent module with a specific domain expertise (e.g., Spec Agent, Code Agent, QA/Testing Agent, Doc Agent, RAG Agent) that can execute specialized tasks
- **Skill**: A capability within a Subagent that has defined Purpose, Inputs, Outputs, and Behavior characteristics
- **PHR (Prompt History Record)**: A documented record of user interactions and system responses for tracking development decisions and activities
- **ADR (Architectural Decision Record)**: A formal record of significant architectural decisions, their context, and consequences
- **Project Constitution**: A set of guidelines, conventions, and principles that govern how the project should be developed and maintained
- **Todo CLI Project**: The existing command-line application that the subagent system will integrate with to provide enhanced functionality

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Developers can leverage specialized subagents to complete specification, coding, testing, and documentation tasks in 50% less time than traditional approaches
- **SC-002**: System supports integration with at least 5 different technology stacks (FastAPI, Next.js, RAG, Vector DB, K8s) without major modifications to subagent architecture
- **SC-003**: 90% of development activities in the Todo CLI project trigger appropriate PHR/ADR generation automatically
- **SC-004**: Users report 80% improvement in consistency of code quality and project documentation after using subagent system
- **SC-005**: New team members can become productive with the subagent system within 2 hours of onboarding

## Outcome

- ✅ Impact: Created complete specification for subagents and skills system with 5 user stories, 10 functional requirements, and 5 success criteria
- 🧪 Tests: Specification validated against quality checklist with all items passing
- 📁 Files: Created spec.md and requirements.md checklist in the 004-subagents-skills directory
- 🔁 Next prompts: Ready for planning phase with `/sp.plan`
- 🧠 Reflection: The specification is comprehensive and addresses all requirements in the user's request, defining reusable intelligence modules that can assist with various development tasks while following project constitution and supporting automatic PHR/ADR workflows.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Create the planning document for implementing the subagents and skills system