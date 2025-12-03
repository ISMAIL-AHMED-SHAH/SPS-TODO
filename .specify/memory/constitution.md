<!--
SYNC IMPACT REPORT
Version change: 1.0.0 → 1.0.1
Added sections: None (confirmed existing principles remain)
Modified principles: Standard Library Preference (confirmed alignment with user requirement)
Removed sections: None
Templates requiring updates:
  - ✅ .specify/templates/plan-template.md - Constitution Check section already reflects existing principles
  - ✅ .specify/templates/spec-template.md - Requirements align with existing principles
  - ✅ .specify/templates/tasks-template.md - Task categorization reflects existing principles
Templates checked but not requiring updates:
  - .gemini/commands/* - No direct references to constitution principles found
Runtime docs checked:
  - README.md - File does not exist
Follow-up TODOs: None
-->
# Todo Console App Constitution

## Core Principles

### Architecture - Single File Application
The entire console application must run fully in-memory. No external database, file storage, JSON storage, or cloud API may be used for persistence (Phase I constraint).

### Language - Python Only
The app must be implemented exclusively in Python (3.10+).

### In-Memory Data Storage
All tasks must be stored in Python in-memory structures such as lists, dicts, or classes.

### Spec-Driven Development
The implementation MUST follow the specification file strictly. No feature may be added or removed unless updated in the spec.

### AI Generation Mandate
All source code and test files must be generated or approved by the AI assistant (Claude Code) based on the current specification and constitution. Manual code changes are strictly forbidden.

### CLI Interface Only
The application must run through a text-based console interface. No GUI or web interface is allowed.

## Additional Constraints

### Clean Architecture
Business logic and UI logic must be separated into functions. No core business logic (add, delete, update) should be inside print/input statements.

### CLI Output Quality
The entire Command Line Interface (CLI) output MUST utilize the Python 'rich' library for improved formatting, colors, and tabular presentation (e.g., for task listing).

### Standard Library Preference
All non-core logic imports must be restricted to the Python Standard Library unless explicitly required by a Constitution rule (like 'rich').

### Reproducibility
Running the specify command on the specification must always reproduce the same structure and functions given the current code.

### No Side Effects
No network calls, external imports beyond Python standard library, or system-level changes are allowed.

### Pure Functions
All core operations (add, update, delete, list) must be deterministic and testable.

## Governance
All implementations must comply with these non-negotiable architectural and behavioral rules. Changes to this constitution require explicit approval and formal amendment procedures. Any code not adhering to these principles is subject to rejection during review.

**Version**: 1.0.1 | **Ratified**: 2025-06-13 | **Last Amended**: 2025-12-03
