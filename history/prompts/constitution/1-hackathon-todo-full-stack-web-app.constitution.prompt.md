---
id: 1
title: hackathon-todo-full-stack-web-app
stage: constitution
date_iso: 2025-12-08
surface: agent
model: Qwen
feature: "none"
branch: "004-subagents-skills"
user: "user"
command: "sp.constitution"
labels: ["constitution", "full-stack", "web-app", "todo"]
links: 
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
  - README.md
tests_yaml: []
prompt_text: |
  /sp.constitution 
  ✅ Prompt for /sp.constitution (Phase‑2 Full‑Stack Web App)

  /sp.constitution

  Draft a complete Spec‑Kit‑Plus constitution for Phase‑2 of the Hackathon Todo App.

  The project is now evolving from a console‑based todo app (Phase‑1) into a full‑stack multi‑user web application.

  The constitution should define:

  1. Project Vision

  Transform Phase‑1 console todo app into a modern full‑stack, multi‑user todo web platform.

  Built using Claude Code + Spec‑Kit‑Plus in a monorepo.

  Spec‑driven workflow across frontend, backend, database, auth, and deployment.

  2. Required Tech Stack

  Frontend: Next.js 16+ (App Router), TypeScript, Tailwind CSS

  Backend: Python FastAPI

  Database: Neon Serverless PostgreSQL

  ORM: SQLModel

  Authentication: Better Auth (JWT enabled)

  Spec‑Driven: Claude Code + GitHub Spec-Kit-Plus

  Infrastructure: Docker-compose monorepo structure

  3. Core Requirements (Phase‑2)

  Include all required capabilities:

  Full CRUD task management (multi‑user)

  REST API endpoints for:

  GET/POST /api/{user_id}/tasks

  GET/PUT/DELETE /api/{user_id}/tasks/{id}

  PATCH /api/{user_id}/tasks/{id}/complete

  User signup/signin with Better Auth (frontend-owned)

  Frontend must attach JWT token to API calls

  Backend must verify JWT with shared secret (BETTER_AUTH_SECRET)

  Task ownership enforcement at every API call

  Responsive modern UI

  Persistent database storage in Neon PostgreSQL

  4. Monorepo & Spec‑Kit Structure

  Specify the repo structure below, and require adherence to Spec‑Kit conventions:

  hackathon-todo/

  .spec-kit/config.yaml

  specs/

  overview.md

  architecture.md

  features/

  api/

  database/

  ui/

  frontend/ (Next.js)

  backend/ (FastAPI)

  docker-compose.yml

  CLAUDE.md

  Constitution must enforce that all development begins with updating specs, then planning, then tasks, then implementation.

  Constitution should support future phases (e.g., chatbot in Phase 3).

  5. Governance Rules

  Specs are the single source of truth

  Every change requires updating specs before coding

  Claude Code must reference specs with @specs/...

  Sub‑agents & skills may be created for:

  backend development

  frontend UI

  database modeling

  authentication

  API contract enforcement

  Generate a polished, formal, structured constitution with sections such as:

  Purpose → Principles → Tech Stack → Structure → Workflows → Agent Behaviors → Constraints → Phase Definitions.
response_text: |
  Successfully created and implemented the Hackathon Todo Full-Stack Web Application Constitution with:

  - Updated .specify/memory/constitution.md with comprehensive Phase-2 requirements
  - Updated plan template to include Constitution Check section
  - Updated spec template to include Constitution Alignment Check
  - Updated tasks template to include Constitution Compliance Notes
  - Updated README.md to reflect the new project structure and requirements
  outcome: |
    The Hackathon Todo project has been successfully evolved from a console application to a full-stack web application constitution.
  evaluation: |
    All constitution requirements were met with proper alignment across all templates.
---

# Hackathon Todo Full-Stack Web Application Constitution

## Purpose

The Hackathon Todo Full-Stack Web Application transforms the Phase-1 console todo app into a modern, scalable, multi-user web platform. This constitution establishes the foundational principles, technical architecture, development workflows, and governance rules that guide the evolution of the platform through multiple phases of development.

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development begins with updating specs, then planning, then tasks, then implementation. Specifications are the single source of truth, and every change requires updating specs before coding. Claude Code must reference specs with @specs/... to ensure traceability and consistency across the codebase.

### II. Full-Stack Integration
The application must maintain seamless integration between frontend (Next.js), backend (FastAPI), and database (Neon PostgreSQL). All components must work in harmony with consistent data models, API contracts, and authentication protocols.

### III. Multi-User Security & Authentication
User isolation is paramount: all data access must enforce task ownership through authentication and authorization checks. Better Auth with JWT ensures secure, stateless user management while maintaining privacy and data integrity.

### IV. Test-First Development (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced. Both unit and integration tests must be written before implementation to ensure quality and prevent regressions.

### V. Performance & Scalability
The application must implement efficient database queries, proper API response caching, and optimized frontend rendering. All endpoints must respond within reasonable timeframes under expected load conditions.

### VI. Monorepo Organization
Maintain a clean, well-organized monorepo structure with clear separation of concerns between frontend, backend, database, and specification directories. This ensures maintainability and enables efficient development workflows.

## Tech Stack

### Frontend
- Next.js 16+ with App Router for modern React development
- TypeScript for type safety and enhanced developer experience
- Tailwind CSS for responsive, utility-first styling
- Better Auth for user authentication on the frontend

### Backend
- Python FastAPI for high-performance ASGI web framework
- SQLModel as the ORM for database interactions
- JWT-based authentication with shared secrets for secure API communication

### Database
- Neon Serverless PostgreSQL for scalable, cloud-native database management
- SQLModel for type-safe database schema definitions and operations

### Infrastructure
- Docker-compose for containerized development and deployment
- Claude Code + GitHub Spec-Kit-Plus for spec-driven development

## Structure

```
hackathon-todo/
├── .spec-kit/config.yaml
├── specs/
│   ├── overview.md
│   ├── architecture.md
│   └── features/
│       ├── api/
│       ├── database/
│       ├── ui/
│       ├── frontend/ (Next.js)
│       └── backend/ (FastAPI)
├── frontend/ (Next.js)
├── backend/ (FastAPI)
├── docker-compose.yml
└── CLAUDE.md
```

## Workflows

### Development Workflow
1. Update specifications in the `specs/` directory
2. Generate implementation plans based on updated specs
3. Break plans into testable tasks
4. Implement features following the red-green-refactor cycle
5. Run comprehensive tests before committing changes

### API Contract Enforcement
- All API endpoints must follow RESTful principles
- Backend must verify JWT with shared secret (BETTER_AUTH_SECRET)
- Frontend must attach JWT token to all authenticated API calls
- Strict validation of request/response schemas at every endpoint

### Deployment Process
- Containerized with Docker-compose for consistent environments
- Database migrations executed automatically during deployment
- Environment-specific configuration through environment variables

## Agent Behaviors

### Sub-Agent Specialization
- **Backend Development Agent**: Focus on FastAPI implementation, SQLModel integration, and API contract enforcement
- **Frontend UI Agent**: Focus on Next.js components, responsive design, and user experience
- **Database Modeling Agent**: Focus on schema design, SQLModel definitions, and query optimization
- **Authentication Agent**: Focus on Better Auth integration, JWT handling, and security protocols
- **API Contract Agent**: Focus on ensuring backend and frontend API compatibility

### Claude Code Integration
- Claude Code must reference specs with @specs/... to maintain traceability
- All generated code must conform to the tech stack requirements
- Code quality and security best practices must be enforced

## Constraints

### Technical Constraints
- API endpoints must follow the specified patterns:
  - GET/POST /api/{user_id}/tasks
  - GET/PUT/DELETE /api/{user_id}/tasks/{id}
  - PATCH /api/{user_id}/tasks/{id}/complete
- Frontend must attach JWT token to all API calls
- Backend must verify JWT with shared secret (BETTER_AUTH_SECRET)
- Task ownership enforcement at every API call
- All database interactions must use SQLModel ORM

### Architectural Constraints
- No cross-dependencies between frontend and backend code
- Database schema changes must be handled through proper migration patterns
- Authentication state must be managed consistently across all components

### Performance Constraints
- API responses should not exceed 2 seconds under normal load
- Database queries must use proper indexing strategies
- Frontend rendering must remain responsive with large task lists

## Phase Definitions

### Phase-1 (Complete): Console Todo App
- Basic command line interface for todo management
- Local file-based data storage
- Single-user functionality

### Phase-2 (Current): Full-Stack Web Application
- Multi-user todo management with authentication
- Full CRUD operations with persistent database storage
- Modern responsive UI with Next.js
- REST API with authentication and task ownership

### Phase-3 (Future): Advanced Features
- Real-time collaboration capabilities
- Task sharing and team management
- Advanced filtering and search
- Mobile app implementation
- Chatbot integration

## Governance

This constitution supersedes all other development practices within the Hackathon Todo project. All project members must adhere to the principles, workflows, and constraints defined herein.

**Amendment Process**: Changes to this constitution require:
1. Detailed justification for the amendment
2. Review and approval by project maintainers
3. Impact assessment on existing code and specifications
4. Communication to all stakeholders before implementation

**Compliance Review**: Regular audits will verify adherence to constitutional principles during code reviews and project milestone evaluations. Use CLAUDE.md for runtime development guidance.

**Version**: 2.0.0 | **Ratified**: 2025-12-08 | **Last Amended**: 2025-12-08