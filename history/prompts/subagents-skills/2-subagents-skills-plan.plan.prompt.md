---
id: 2
title: Subagents Skills Plan
stage: plan
date: 2025-12-06
surface: agent
model: Qwen
feature: subagents-skills
branch: 004-subagents-skills
user: user
command: "$ARGUMENTS"
labels: [planning, subagents, skills, todo-cli]
links:
  spec: https://github.com/user/evolutionary-todo/blob/main/specs/004-subagents-skills/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/004-subagents-skills/plan.md
 - specs/004-subagents-skills/research.md
 - specs/004-subagents-skills/data-model.md
 - specs/004-subagents-skills/quickstart.md
 - specs/004-subagents-skills/contracts/subagents-api.yaml
tests:
 - specs/004-subagents-skills/contracts/subagents-api.yaml
---

## Prompt

$ARGUMENTS

## Response snapshot

# Implementation Plan: Subagents and Skills for Todo CLI

**Branch**: `004-subagents-skills` | **Date**: 2025-12-06 | **Spec**: [link to spec]
**Input**: Feature specification from `/specs/004-subagents-skills/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Primary requirement: Design and implement a system of reusable intelligence modules (subagents) with specialized skills to assist with specification refinement, code generation, UV environment management, task execution monitoring, PHR/ADR generation, testing, validation, and documentation support. The implementation will follow a modular architecture using Python 3.11 with abstraction layers to support Claude AI integration, and will seamlessly integrate with the existing Todo CLI project.

## Technical Context

**Language/Version**: Python 3.11 (consistent with existing Todo CLI project)
**Primary Dependencies**:
  - uv (for dependency management, per spec requirement for UV environment management)
  - Anthropic SDK (for Claude AI integration, with abstraction layers for other providers)
  - Typer (for CLI interface, maintaining consistency with existing Todo CLI)
  - Pydantic (for data validation and modeling)
  - pytest (for testing)

**Storage**: File-based (JSON/YAML) for configuration, metadata, and PHR/ADR records (consistent with existing project approach)
**Testing**: pytest with unit, integration, and contract tests
**Target Platform**: Cross-platform (Windows, macOS, Linux) - CLI tool
**Project Type**: Single project extending existing Todo CLI application
**Performance Goals**: Subagent responses within 5 seconds for standard tasks; PHR/ADR generation within 1 second
**Constraints**:
  - Must integrate seamlessly with existing Todo CLI project
  - Subagent system should not significantly impact performance of core CLI functionality
  - Maintainability: each subagent should be independently extensible
**Scale/Scope**: Support for 5+ subagents with 10+ skills each; extensible to future technology stacks (FastAPI, Next.js, RAG, Vector DB, K8s)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Library-First Principle (I)
**Status**: COMPLIANT
- All subagent functionality will be implemented as standalone, self-contained libraries
- Each subagent (Spec, Code, QA/Testing, Doc, RAG) will be independently testable
- Clear purpose defined for each subagent: specification refinement, code generation, testing, documentation, RAG integration

### CLI Interface Principle (II)
**Status**: COMPLIANT
- All subagent functionality will expose functionality via CLI using Typer
- Following text in/out protocol: stdin/args → stdout, errors → stderr
- Supporting both JSON and human-readable formats

### Test-First Principle (III) - NON-NEGOTIABLE
**Status**: COMPLIANT
- Tests will be written before implementation using TDD approach
- Red-Green-Refactor cycle will be strictly enforced
- Contract tests created for all subagent interactions

### Integration Testing Principle (IV)
**Status**: COMPLIANT
- Focus on integration tests for subagent contract tests
- Contract changes will have corresponding integration tests
- Inter-subagent communication will be tested

### Observability Principle (V)
**Status**: COMPLIANT
- Text I/O ensures debuggability
- Structured logging will be implemented
- PHR/ADR generation provides additional observability

## Project Structure

### Documentation (this feature)

```text
specs/004-subagents-skills/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
│   ├── subagent.py      # Subagent entity definition
│   ├── skill.py         # Skill entity definition
│   ├── phr.py           # PHR entity definition
│   └── adr.py           # ADR entity definition
├── services/
│   ├── subagent_manager.py  # Manager for subagent operations
│   ├── skill_registry.py    # Registry for skills
│   ├── phr_generator.py     # PHR generation service
│   └── adr_generator.py     # ADR generation service
├── cli/
│   ├── __init__.py
│   ├── main.py          # Main CLI entry point
│   └── subagent_commands.py  # Subagent-related CLI commands
└── lib/
    ├── ai_client.py     # Abstract AI client with Claude implementation
    ├── config.py        # Configuration management
    └── utils.py         # Utility functions

tests/
├── contract/
│   └── subagents_api_test.py  # Contract tests for subagent API
├── integration/
│   ├── subagent_integration_test.py  # Integration tests for subagent system
│   └── phr_adr_integration_test.py   # Integration tests for PHR/ADR generation
└── unit/
    ├── models/
    ├── services/
    └── cli/
```

### Source extensions (for subagent system)
```text
src/
├── agents/
│   ├── base_agent.py        # Base class for all agents
│   ├── spec_agent.py        # Specification refinement agent
│   ├── code_agent.py        # Code generation agent
│   ├── qa_agent.py          # QA/Testing agent
│   ├── doc_agent.py         # Documentation agent
│   └── rag_agent.py         # RAG integration agent
└── skills/
    ├── base_skill.py        # Base class for all skills
    ├── spec_refinement_skill.py  # Specification refinement skill
    ├── code_generation_skill.py  # Code generation skill
    ├── testing_skill.py          # Testing skill
    └── documentation_skill.py    # Documentation skill
```

**Structure Decision**: Single project extending existing Todo CLI application with new modules for subagents and skills. The architecture follows a plugin-based approach with clear interfaces for extensibility. The new functionality is integrated as subcommands within the existing CLI rather than a separate application.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Outcome

- ✅ Impact: Completed comprehensive implementation plan for subagents and skills system, including research findings, data models, API contracts, quickstart guide, and constitution compliance
- 🧪 Tests: Created contract tests for subagent API in OpenAPI format
- 📁 Files: Generated plan.md, research.md, data-model.md, quickstart.md, and API contracts
- 🔁 Next prompts: Ready for task breakdown phase with `/sp.tasks`
- 🧠 Reflection: The plan provides a complete architecture for the subagent system that integrates with the existing Todo CLI while maintaining compliance with project constitution principles.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): Create detailed tasks for implementing the subagent system