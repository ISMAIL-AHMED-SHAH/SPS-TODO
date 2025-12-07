# Todo Console Application Setup Scripts Documentation

## Overview
This document provides comprehensive documentation for all setup and activation scripts included in the Todo Console Application project. These scripts facilitate the creation of an isolated Python environment for developing and running the application.

## Setup Scripts

### Python Setup Script (`setup/setup.py`)
This is the primary setup script that automates the creation of a virtual environment with all necessary dependencies.

#### Features:
- Checks Python version (requires 3.10+)
- Attempts to use 'uv' if available, falls back to 'venv'
- Creates a virtual environment in `./venv`
- Installs required dependencies from `requirements.txt`
- Includes comprehensive error handling
- Provides verification of the setup process

#### Usage:
```bash
python setup/setup.py
```

#### Error Handling:
- Checks if Python 3.10+ is installed
- Verifies 'uv' availability and falls back to 'venv' if needed
- Handles permission errors during environment creation
- Validates dependency installation

### Unix Setup Script (`setup/setup.sh`)
Shell script for Unix-like systems (Linux/macOS) that performs the same function as the Python script.

#### Features:
- Same functionality as `setup/setup.py`
- Designed for Unix-like environments
- Includes environment reset capability

#### Usage:
```bash
./setup/setup.sh
# or
bash setup/setup.sh
```

### Windows Setup Script (`setup/setup.bat`)
Batch script for Windows systems that performs the same function as the Python script.

#### Features:
- Same functionality as `setup/setup.py`
- Designed for Windows environments
- Includes environment reset capability

#### Usage:
```cmd
setup\setup.bat
```

## Activation Scripts

### Unix Activation Script (`scripts/activate_env.sh`)
Activates the virtual environment and prepares the environment for running the application.

#### Features:
- Checks if virtual environment exists
- Activates the virtual environment
- Verifies that 'rich' library is available
- Optionally runs the application after activation
- Provides user-friendly prompts

#### Usage:
```bash
source scripts/activate_env.sh
```

### Windows Activation Script (`scripts/activate_env.bat`)
Activates the virtual environment on Windows systems.

#### Features:
- Checks if virtual environment exists
- Activates the virtual environment
- Verifies that 'rich' library is available
- Optionally runs the application after activation
- Provides user-friendly prompts

#### Usage:
```cmd
scripts\activate_env.bat
```

## Dependencies

### Primary Dependencies
- Python 3.10 or higher
- Either `uv` (recommended) or `venv` (built-in) for virtual environments
- `pip` for dependency management

### Runtime Dependencies
All runtime dependencies are listed in `requirements.txt`, which currently includes:
- `rich` - For enhanced CLI formatting and presentation

## Project Configuration

### `pyproject.toml`
Contains project metadata and configuration for development tools:
- Poetry configuration for dependency management
- Black formatter settings
- Pytest configuration

## Setup Process Flow

1. **Environment Detection**:
   - Python version check
   - 'uv' availability check
   - Existing environment detection (for reset functionality)

2. **Virtual Environment Creation**:
   - Selection of appropriate tool (uv/venv)
   - Creation of virtual environment in `./venv`

3. **Dependency Installation**:
   - Installation of packages from `requirements.txt`
   - Verification of installations

4. **Verification**:
   - Confirmation that virtual environment was created
   - Verification that dependencies are accessible
   - Generation of activation scripts if needed

## Error Codes

The setup scripts use the following exit codes to indicate different error conditions:
- `0` - Success
- `1` - General error or missing Python
- `2` - Permission error during environment creation
- `3` - Dependency installation error
- `4` - Virtual environment not found during activation
- `5` - Missing dependencies after setup

## Cross-Platform Compatibility

All scripts are designed to work across different platforms:
- Unix/MacOS: Shell scripts and batch equivalents
- Windows: Batch scripts and PowerShell equivalents

## Troubleshooting Common Issues

### Python Version Issues
- **Problem**: "Error: Python version X.X is less than required 3.10"
- **Solution**: Install Python 3.10 or higher

### Permission Errors
- **Problem**: "Error: Permission denied when creating virtual environment"
- **Solution**: Run with appropriate permissions or check directory access rights

### Missing 'uv' Tool
- **Problem**: Script falls back to 'venv' even though 'uv' is installed
- **Solution**: Ensure 'uv' is in your PATH

## Best Practices

### For Developers
- Always run the setup script before starting development
- Use the activation scripts before running the application
- Verify the virtual environment activation with `which python` (Unix) or `where python` (Windows)

### For Users
- Run the setup script once after cloning the repository
- Use the activation script to enter the environment before running the app
- Remember to deactivate the environment when done: `deactivate`

## Maintenance

### Updating Dependencies
1. Modify `requirements.txt` with new dependencies
2. Re-run the setup script to update the virtual environment

### Updating Scripts
Changes to setup scripts should be synchronized across all platforms (Python, shell, and batch versions) to ensure consistent behavior.

## Security Considerations
- All virtual environment operations are contained within the project directory
- No external system modifications are made
- Dependencies are verified through package managers