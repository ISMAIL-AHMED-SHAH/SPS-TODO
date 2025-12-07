# Data Model: Initial Setup & Virtual Environment

**Feature**: 002-initial-setup  
**Date**: 2025-12-03  
**Status**: Draft

## Overview

This document defines the conceptual data model for the initial setup and virtual environment creation process. Since this is a setup feature rather than a functional application, the data model focuses on configuration and setup parameters.

## Key Entities

### Setup Configuration

The setup configuration represents the parameters and options for the virtual environment setup process.

#### Attributes
- **python_version** (string, required)
  - Specifies the required Python version for the project
  - Value: "3.10+" (as specified in constitution)

- **virtual_environment_tool** (enum, required)
  - The tool to be used for virtual environment creation
  - Possible values: "uv", "venv"
  - Default: "uv" (preferred for speed and reliability)

- **dependencies** (list of strings, required)
  - List of Python packages to install in the virtual environment
  - Current value: ["rich"] (as specified in requirements)

- **platform** (string, required)
  - Target platform for the setup process
  - Values: "windows", "macos", "linux", "cross-platform"

- **setup_timeout** (integer, optional)
  - Maximum time (in seconds) allowed for the setup process
  - Default: 120 (2 minutes per success criteria)

### Virtual Environment

The virtual environment represents the isolated Python environment that will be created.

#### Attributes
- **name** (string, required)
  - Name of the virtual environment directory
  - Default: "venv"

- **path** (string, required)
  - Path to the virtual environment directory
  - Default: "./venv" (relative to project root)

- **python_interpreter** (string, required)
  - Path to the Python interpreter used to create the environment
  - Determined automatically from user's system

- **activated** (boolean, required)
  - Indicates whether the virtual environment is currently activated
  - Default: false

- **dependencies_installed** (boolean, required)
  - Indicates whether required dependencies have been installed
  - Default: false

### Setup Script Configuration

Configuration parameters for the setup scripts.

#### Attributes
- **script_language** (string, required)
  - Language of the primary setup script
  - Value: "python"

- **fallback_scripts** (list of strings, optional)
  - List of platform-specific setup scripts to use as fallbacks
  - Example: ["setup.sh", "setup.bat"]

- **activation_scripts** (list of strings, optional)
  - List of scripts for activating the virtual environment on different platforms
  - Values: ["activate_env.sh", "activate_env.bat"]

## Relationships

- One **Setup Configuration** defines the parameters for creating one **Virtual Environment**
- One **Setup Configuration** may specify multiple **Setup Script Configuration** entries for different platforms
- One **Virtual Environment** is created using one **Setup Configuration**

## Validation Rules

1. **python_version** must be "3.10" or higher
2. **virtual_environment_tool** must be either "uv" or "venv"
3. **dependencies** must include "rich" as specified in requirements
4. **setup_timeout** must be positive and not exceed 300 seconds (5 minutes)
5. **name** for the virtual environment must not conflict with existing directories

## State Transitions

### Setup Process States
- **NOT_STARTED** → **CHECKING_PREREQUISITES** (when setup begins)
- **CHECKING_PREREQUISITES** → **CREATING_ENVIRONMENT** (when prerequisites are met)
- **CREATING_ENVIRONMENT** → **INSTALLING_DEPENDENCIES** (when environment is created)
- **INSTALLING_DEPENDENCIES** → **VALIDATING_SETUP** (when dependencies are installed)
- **VALIDATING_SETUP** → **COMPLETED** (when validation passes)
- **ERROR_STATE** → **COMPLETED** (when error occurs but process ends)

## Storage Model

The setup configuration is specified in:
- The requirements in the feature spec
- The implementation plan
- The final setup scripts themselves

The actual virtual environment creates its own internal storage structure following Python virtual environment conventions.