# ADR: Using UV for Python Environment Management

## Status

Proposed | Accepted | Deprecated | Superseded by [ADR-002]

## Context

We are setting up a Python development environment for the Todo Console Application. Traditionally, Python environments are managed using `pip` and `venv`, but we have the option to use newer tools like `uv` from Astral which promises significantly faster operations.

## Decision

We will use `uv` (https://github.com/astral-sh/uv) as our primary tool for Python environment and package management for this project.

## Rationale

The decision to use `uv` is based on several factors:

1. **Performance**: `uv` offers notably faster dependency resolution and installation compared to traditional `pip`
2. **Compatibility**: `uv` is designed as a drop-in replacement for `pip` and `venv` operations
3. **Ecosystem**: `uv` is gaining traction in the Python community as a modern alternative
4. **Workflow efficiency**: Faster operations lead to improved developer experience

## Consequences

### Positive
- Faster environment setup and dependency installation
- Improved developer workflow
- Modern tool adoption

### Negative
- Additional learning curve for developers unfamiliar with `uv`
- Potential compatibility issues with very specific pip configurations
- Another tool to manage in the development environment

## Alternatives Considered

- **Traditional pip/venv**: Stable but slower
- **Poetry**: More feature-rich but with increased complexity
- **Conda/Pipenv**: Deviates from standard Python tooling ecosystem

## Notes

This ADR will be revisited if any critical compatibility issues emerge during development.