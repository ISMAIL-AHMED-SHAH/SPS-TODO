# Quickstart Guide: Initial Setup & Virtual Environment

**Feature**: 002-initial-setup  
**Date**: 2025-12-03  
**Status**: Draft

## Overview

This guide provides instructions for quickly setting up the Python virtual environment for the Todo Console Application project. The setup process creates an isolated Python environment with all required dependencies.

## Prerequisites

- Python 3.10 or higher installed on your system
- Access to command line/terminal
- Network connectivity to install dependencies

## Setup Process

### 1. Clone or Download the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Run the Setup Script
Choose the appropriate command for your operating system:

**For Unix-like systems (macOS, Linux):**
```bash
# Using the shell script
./setup/setup.sh

# Or run the Python setup directly
python setup/setup.py
```

**For Windows:**
```cmd
# Using the batch script
setup\setup.bat

# Or run the Python setup directly
python setup/setup.py
```

### 3. Verify Setup Completion
Once the setup completes successfully, you'll see a message confirming that the virtual environment has been created with the 'rich' library installed.

## Using the Virtual Environment

After setup, you can run the application in the virtual environment using one of these approaches:

**Method 1: Using activation scripts**
```bash
# Unix-like systems
source scripts/activate_env.sh

# Windows
scripts\activate_env.bat
```

**Method 2: Manual activation**
```bash
# Activate the virtual environment
source venv/bin/activate  # On Unix-like systems
# or
venv\Scripts\activate     # On Windows

# Run the application
python src/todo_app.py
```

## Setup Process Details

The setup process performs the following steps:

1. Checks that Python 3.10+ is available on your system
2. Determines the best virtual environment tool ('uv' if available, otherwise 'venv')
3. Creates a new virtual environment in the 'venv' directory
4. Installs the 'rich' library as specified in the requirements
5. Verifies the installation by confirming the environment is properly configured

## Troubleshooting

### Common Issues

**"Python not found" error:**
- Ensure Python 3.10+ is installed and in your system PATH
- Verify installation with `python --version` or `python3 --version`

**Permission errors:**
- Ensure you have write permissions in the project directory
- On Unix-like systems, you may need to make the setup script executable: `chmod +x setup/setup.sh`

**If 'uv' is not available:**
- The setup will automatically fall back to 'venv'
- Both tools provide equivalent functionality for this project

## What's Next

After successful setup, you can:

1. Run the application: `python src/todo_app.py` (with virtual environment activated)
2. Develop new features in the isolated environment
3. Run tests to ensure everything is working properly