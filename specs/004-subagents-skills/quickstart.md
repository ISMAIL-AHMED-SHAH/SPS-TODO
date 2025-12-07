# Quickstart: Subagents and Skills System

This guide will help you get started with the Subagents and Skills system for the Todo CLI project.

## Prerequisites

- Python 3.11 or higher
- `uv` package manager installed
- Access to Claude API (Anthropic API key)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Create and activate a virtual environment using uv:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   uv pip install -r requirements.txt
   ```

## Setup

1. Set up your Anthropic API key in environment variables:
   ```bash
   export ANTHROPIC_API_KEY="your-api-key-here"
   ```

2. Configure the subagent system by creating a `subagents.yaml` configuration file in your project root:
   ```yaml
   # Configuration for subagents
   subagents:
     - id: spec-agent
       name: Spec Agent
       domain: specification
       description: Assists with creating and refining specifications
       skills:
         - id: spec-refinement
           name: Specification Refinement
           purpose: Refines high-level feature descriptions into detailed specifications
           inputs:
             - name: feature_description
               type: string
               required: true
           outputs:
             - name: specification
               type: string
               description: Detailed specification document
     - id: code-agent
       name: Code Agent
       domain: code-generation
       description: Generates code based on specifications
       skills:
         - id: code-generation
           name: Code Generation
           purpose: Generates code from specifications
           inputs:
             - name: specification
               type: string
               required: true
           outputs:
             - name: code
               type: string
               description: Generated code
   ```

## Basic Usage

### Using Subagents

To use subagents, you'll interact with them through the Todo CLI:

```bash
# Run specification refinement
todo-cli subagent spec-agent spec-refinement --feature-description "Create a user authentication system"

# Generate code from a specification
todo-cli subagent code-agent code-generation --specification "specification.md"
```

### PHR/ADR Generation

The system automatically generates PHR and ADR records when appropriate:

```bash
# The following command will automatically generate a PHR record
todo-cli add-task "Implement user login functionality"

# Creating a new subagent will trigger ADR generation
todo-cli create-agent "New Agent Name"
```

## Configuration

You can customize the system behavior by modifying the `subagents.yaml` file:

- Add new subagents to the `subagents` list
- Define new skills for existing subagents
- Adjust configuration parameters like timeout values
- Customize PHR/ADR generation triggers

## Troubleshooting

1. **"API key not found" error**: Ensure your Anthropic API key is set in environment variables
2. **Subagent not found**: Check that the subagent is properly defined in `subagents.yaml`
3. **Performance issues**: Check your API usage limits with Anthropic

## Next Steps

- Explore advanced usage patterns in the full documentation
- Learn how to create your own custom subagents and skills
- Understand how to extend the system for new technology stacks (FastAPI, Next.js, etc.)