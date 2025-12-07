# Data Model: Subagents and Skills System

## Core Entities

### Subagent
Represents an intelligent module with a specific domain expertise.

**Fields**:
- `id`: Unique identifier for the subagent
- `name`: Human-readable name of the subagent (e.g., "Spec Agent", "Code Agent")
- `domain`: The specific domain expertise of the subagent
- `description`: Brief description of what the subagent does
- `skills`: List of skills associated with this subagent
- `config`: Configuration parameters for the subagent

**Validation rules**:
- `id` must be unique across all subagents
- `name` must not be empty
- `domain` must be one of predefined domains
- `skills` must contain at least one skill

**State transitions**: N/A

### Skill
A capability within a Subagent that has defined Purpose, Inputs, Outputs, and Behavior characteristics.

**Fields**:
- `id`: Unique identifier for the skill
- `name`: Human-readable name of the skill
- `purpose`: Description of what the skill is designed to do
- `inputs`: Definition of inputs required by the skill (type, format, validation)
- `outputs`: Definition of outputs produced by the skill (type, format)
- `behavior`: Description of how the skill behaves under different conditions
- `subagent_id`: Reference to the parent subagent

**Validation rules**:
- `id` must be unique across all skills
- `name` must not be empty
- `purpose` must be defined
- `inputs` must be properly structured
- `subagent_id` must reference an existing subagent

**State transitions**: N/A

### PHR (Prompt History Record)
A documented record of user interactions and system responses for tracking development decisions and activities.

**Fields**:
- `id`: Unique identifier for the PHR
- `title`: Title of the PHR
- `stage`: Stage of development (spec, plan, tasks, red, green, refactor, explainer, misc, general)
- `date`: ISO date in YYYY-MM-DD format
- `surface`: Surface type (agent, api, cli, web, etc.)
- `model`: AI model used (e.g., gpt-4, claude-3, etc.)
- `feature`: Feature name the PHR relates to
- `branch`: Git branch the PHR relates to
- `user`: User who initiated the interaction
- `command`: Command that was executed
- `labels`: List of labels for categorization
- `links`: Links to related resources (spec, ticket, ADR, PR)
- `files`: List of files created/modified
- `tests`: List of tests run/added
- `prompt_text`: Full text of user prompt (verbatim)
- `response_text`: Key assistant output
- `outcome`: Impact, tests summary, files summary, etc.

**Validation rules**:
- `id` must be unique
- `title` must be 3-7 words
- `stage` must be one of the defined stages
- `date` must be in valid ISO format

**State transitions**: N/A

### ADR (Architectural Decision Record)
A formal record of significant architectural decisions, their context, and consequences.

**Fields**:
- `id`: Unique identifier for the ADR
- `title`: Title of the ADR
- `date`: ISO date in YYYY-MM-DD format
- `status`: Status of the decision (proposed, accepted, deprecated, superseded)
- `authors`: List of authors
- `content`: The full content of the ADR record
- `context`: The context that led to the decision
- `decision`: The decision that was made
- `consequences`: The consequences of the decision

**Validation rules**:
- `id` must be unique
- `title` must not be empty
- `date` must be in valid ISO format
- `status` must be one of the defined statuses

**State transitions**: 
- Proposed → Accepted
- Accepted → Deprecated/Superseded

### Project Constitution
A set of guidelines, conventions, and principles that govern how the project should be developed and maintained.

**Fields**:
- `version`: Version of the constitution
- `ratified_date`: Date the constitution was ratified
- `last_amended_date`: Date the constitution was last updated
- `principles`: List of core principles
- `constraints`: Additional constraints and requirements
- `workflow`: Development workflow requirements
- `governance`: Governance rules

**Validation rules**:
- `version` must follow semantic versioning
- `ratified_date` must be a valid date
- `principles` must not be empty

**State transitions**: N/A

### Todo CLI Project
The existing command-line application that the subagent system will integrate with to provide enhanced functionality.

**Fields**:
- `name`: Name of the CLI project
- `version`: Version of the CLI project
- `commands`: List of available commands
- `config`: Configuration parameters
- `subagent_integration`: Configuration for subagent integration

**Validation rules**:
- `name` must not be empty
- `version` must follow semantic versioning

**State transitions**: N/A