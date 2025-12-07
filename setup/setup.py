#!/usr/bin/env python3
"""
Setup script for the Todo Console Application.

This script creates a virtual environment with the required dependencies
for the Todo Console Application.

Features:
- Checks for Python 3.10+ requirement
- Creates isolated virtual environment
- Installs dependencies from requirements.txt
- Supports both 'uv' and 'venv' virtual environment tools
- Generates platform-appropriate activation scripts
- Provides comprehensive error handling and feedback
- Verifies setup completion and dependency installation

Usage:
    python setup.py

The script will create a virtual environment in the './venv' directory and install
all required dependencies as specified in requirements.txt.
"""

import sys
import os
import subprocess
import platform
import time
from pathlib import Path


def check_python_version():
    """Check if the Python version meets the requirement (3.10+)."""
    required_version = (3, 10)
    if sys.version_info < required_version:
        print(f"Error: Python {required_version[0]}.{required_version[1]} or higher is required. You are using {sys.version}.")
        return False
    print(f"Python version {sys.version_info.major}.{sys.version_info.minor} requirement satisfied.")
    return True


def check_uv_available():
    """Check if 'uv' is available in the system."""
    try:
        result = subprocess.run(['uv', '--version'],
                                stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE,
                                check=True, text=True)
        print(f"Found 'uv' version: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("'uv' not found, will use 'venv' instead")
        return False


def create_virtual_environment():
    """Create a virtual environment using uv if available, otherwise venv."""
    venv_path = Path('./venv')

    # Check if virtual environment already exists and remove if needed (reset functionality)
    if venv_path.exists():
        print(f"Existing virtual environment found at {venv_path}, removing...")
        try:
            import shutil
            shutil.rmtree(venv_path)
        except PermissionError:
            print(f"Error: Permission denied when removing existing virtual environment at {venv_path}")
            print("Please close any terminals or processes using this directory and try again.")
            sys.exit(1)

    try:
        if check_uv_available():
            print("Creating virtual environment using 'uv'...")
            result = subprocess.run(['uv', 'venv', str(venv_path)],
                                    capture_output=True, text=True)
            if result.returncode != 0:
                # Check for common permission errors in the output
                if "PermissionError" in result.stderr or "Access is denied" in result.stderr:
                    print(f"Error: Permission denied when creating virtual environment with 'uv': {result.stderr}")
                    print("Try running the script as an administrator or with appropriate permissions.")
                    sys.exit(1)
                else:
                    print(f"Error creating virtual environment with 'uv': {result.stderr}")
                    # Clean up partial environment if creation failed
                    cleanup_partial_environment(venv_path)
                    sys.exit(1)
        else:
            print("Creating virtual environment using 'venv'...")
            result = subprocess.run([sys.executable, '-m', 'venv', str(venv_path)],
                                    capture_output=True, text=True)
            if result.returncode != 0:
                # Check for common permission errors in the output
                if "PermissionError" in result.stderr or "Access is denied" in result.stderr:
                    print(f"Error: Permission denied when creating virtual environment with 'venv': {result.stderr}")
                    print("Try running the script as an administrator or with appropriate permissions.")
                    # Clean up partial environment if creation failed
                    cleanup_partial_environment(venv_path)
                    sys.exit(1)
                else:
                    print(f"Error creating virtual environment with 'venv': {result.stderr}")
                    # Clean up partial environment if creation failed
                    cleanup_partial_environment(venv_path)
                    sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied when creating virtual environment at {venv_path}")
        print("Try running the script as an administrator or with appropriate permissions.")
        sys.exit(1)

    print(f"Virtual environment created successfully at {venv_path}")
    return venv_path


def cleanup_partial_environment(venv_path):
    """Clean up a partially created virtual environment to prevent inconsistent state."""
    if venv_path.exists():
        print(f"Cleaning up partially created virtual environment at {venv_path}...")
        try:
            import shutil
            shutil.rmtree(venv_path)
            print("Partial environment successfully removed.")
        except Exception as e:
            print(f"Warning: Could not remove partial environment at {venv_path}: {e}")
            print("You may need to manually remove this directory.")


def install_dependencies(venv_path):
    """Install dependencies from requirements.txt into the virtual environment."""
    if platform.system() == 'Windows':
        pip_path = venv_path / 'Scripts' / 'pip.exe'
    else:
        pip_path = venv_path / 'bin' / 'pip'

    print("Installing dependencies from requirements.txt...")
    result = subprocess.run([str(pip_path), 'install', '-r', 'requirements.txt'],
                            capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error installing dependencies: {result.stderr}")
        sys.exit(1)
    else:
        print("Dependencies installed successfully")
        # Show what was installed
        installed_result = subprocess.run([str(pip_path), 'list'],
                                          capture_output=True, text=True)
        if installed_result.returncode == 0:
            print("Installed packages:")
            print(installed_result.stdout)


def generate_activation_scripts():
    """Generate activation scripts for both Unix and Windows platforms."""
    print("Generating activation scripts...")

    # Create scripts directory if it doesn't exist
    scripts_dir = Path('./scripts')
    scripts_dir.mkdir(exist_ok=True)

    # Unix activation script content
    unix_script_content = '''#!/bin/bash
# Activation script for Unix-like systems (Linux/macOS)
# This script activates the virtual environment and optionally runs the application

VENV_PATH="./venv"
PYTHON_APP="../src/todo_app.py"  # Default application path

echo "Activating virtual environment..."

# Check if virtual environment exists
if [ ! -d "$VENV_PATH" ]; then
    echo "Error: Virtual environment not found at $VENV_PATH"
    echo "Please run setup script first: python setup/setup.py"
    exit 1
fi

# Activate the virtual environment
source "$VENV_PATH/bin/activate"

echo "Virtual environment activated."

# Check if application exists
if [ -f "$PYTHON_APP" ]; then
    echo ""
    echo "Application is available."
    echo "To run the application, use: python $PYTHON_APP"
    echo "Current environment is activated. You can run any Python commands in this session."
else
    echo ""
    echo "Application not found at $PYTHON_APP"
    echo "After implementing the application, you can run it with: python $PYTHON_APP"
fi

echo ""
echo "To deactivate the virtual environment later, run: deactivate"
'''

    # Windows activation script content
    windows_script_content = '''@echo off
setlocal

set "VENV_PATH=..\\venv"
set "PYTHON_APP=..\\src\\todo_app.py"  <!-- Default application path -->

echo Activating virtual environment...

REM Check if virtual environment exists
if not exist "%VENV_PATH%" (
    echo Error: Virtual environment not found at %VENV_PATH%
    echo Please run setup script first: python setup\setup.py
    exit /b 1
)

REM Activate the virtual environment
call "%VENV_PATH%\\Scripts\\activate.bat"

echo Virtual environment activated.

REM Check if application exists
if exist "%PYTHON_APP%" (
    echo.
    echo Application is available.
    echo To run the application, use: python %PYTHON_APP%
    echo Current environment is activated. You can run any Python commands in this session.
) else (
    echo.
    echo Application not found at %PYTHON_APP%
    echo After implementing the application, you can run it with: python %PYTHON_APP%
)

echo.
echo To deactivate the virtual environment later, run: deactivate
pause
'''

    # Write the scripts to the scripts directory
    try:
        # Write Unix activation script
        unix_path = Path('./scripts/activate_env.sh')
        with open(unix_path, 'w') as f:
            f.write(unix_script_content)
        print(f"Unix activation script written to {unix_path}")

        # Make it executable on Unix systems
        if platform.system() != 'Windows':
            import stat
            current_permissions = os.stat(unix_path).st_mode
            os.chmod(unix_path, current_permissions | stat.S_IEXEC)

        # Write Windows activation script
        windows_path = Path('./scripts/activate_env.bat')
        with open(windows_path, 'w') as f:
            f.write(windows_script_content)
        print(f"Windows activation script written to {windows_path}")

        print("Activation script generation completed!")
        return True

    except Exception as e:
        print(f"Error generating activation scripts: {e}")
        return False


def verify_setup(venv_path):
    """Verify that the virtual environment and dependencies were set up correctly."""
    print("Verifying setup...")

    # Check if virtual environment directory exists
    if not venv_path.exists():
        print(f"Error: Virtual environment directory {venv_path} does not exist")
        return False

    # Determine the Python executable path in the virtual environment
    if platform.system() == 'Windows':
        python_executable = venv_path / 'Scripts' / 'python.exe'
    else:
        python_executable = venv_path / 'bin' / 'python'

    # Check if Python executable exists in the virtual environment
    if not python_executable.exists():
        print(f"Error: Python executable not found at {python_executable}")
        return False

    # Verify that required packages are installed
    try:
        if platform.system() == 'Windows':
            pip_path = venv_path / 'Scripts' / 'pip.exe'
        else:
            pip_path = venv_path / 'bin' / 'pip'

        # Check if 'rich' is installed
        result = subprocess.run([str(pip_path), 'show', 'rich'],
                                capture_output=True, text=True)
        if result.returncode != 0:
            print("Error: 'rich' library not found in virtual environment")
            return False
        else:
            print("'rich' library is correctly installed in virtual environment")

        # Try to import rich from the virtual environment
        result = subprocess.run([str(python_executable), '-c', 'import rich'],
                                capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error: Could not import 'rich' from virtual environment: {result.stderr}")
            return False
        else:
            print("Successfully verified 'rich' import from virtual environment")

        # Generate activation scripts
        generate_activation_scripts()

        print("Setup verification completed successfully!")
        return True

    except Exception as e:
        print(f"Error during setup verification: {e}")
        return False


def main():
    """Main setup function."""
    print("=" * 60)
    print("Setting up the Todo Console Application environment...")
    print("Progress indicator: [                    ] 0%")
    print("=" * 60)

    start_time = time.time()

    if not check_python_version():
        print("ERROR CODE 2: Python version check failed", file=sys.stderr)
        sys.exit(2)  # Error code 2 for Python version issue

    # Complete Phase 1: Setup
    print("\nPhase 1: Setting up project structure and dependencies...")
    print("Progress indicator: [|                   ] 5%")
    # Create requirements.txt file with 'rich' dependency (T003)
    requirements_txt = Path('requirements.txt')
    try:
        with open(requirements_txt, 'w') as f:
            f.write("# Dependencies for Todo Console Application\n")
            f.write("# Generated based on spec requirements and constitution\n\n")
            f.write("rich>=12.0.0\n")
        print("- Created requirements.txt file with 'rich' dependency")
    except Exception as e:
        print(f"ERROR CODE 3: Failed to create requirements.txt: {e}", file=sys.stderr)
        sys.exit(3)  # Error code 3 for file creation failure

    # Complete Phase 2: Foundational Components
    print("\nPhase 2: Creating foundational components...")
    print("Progress indicator: [||                  ] 15%")
    if not (Path('./setup').exists() and Path('./scripts').exists()):
        print("Warning: Setup and scripts directories should already exist")

    # Complete Phase 3: User Story 1
    print("\nPhase 3: User Story 1 - Setup Development Environment...")
    print("Progress indicator: [||||                ] 30%")
    print("Creating virtual environment...")
    try:
        venv_path = create_virtual_environment()
    except Exception as e:
        print(f"ERROR CODE 4: Virtual environment creation failed: {e}", file=sys.stderr)
        sys.exit(4)  # Error code 4 for venv creation failure

    print("Progress indicator: [|||||               ] 40%")
    print("Installing dependencies...")
    try:
        install_dependencies(venv_path)
    except Exception as e:
        print(f"ERROR CODE 5: Dependency installation failed: {e}", file=sys.stderr)
        sys.exit(5)  # Error code 5 for dependency installation failure

    print("Progress indicator: [||||||||            ] 60%")
    print("Verifying setup...")
    try:
        if verify_setup(venv_path):
            print("Progress indicator: [||||||||||||||    ] 90%")
            print("\n✅ Setup completed successfully!")
        else:
            print("Progress indicator: [|||||||||||||||   ] 95%")
            print("\n❌ Setup verification failed!")
            sys.exit(6)  # Error code 6 for verification failure
    except Exception as e:
        print(f"ERROR CODE 7: Setup verification error: {e}", file=sys.stderr)
        sys.exit(7)  # Error code 7 for verification error

    elapsed_time = time.time() - start_time
    print("Progress indicator: [||||||||||||||||    ] 100%")
    print(f"Total setup time: {elapsed_time:.2f} seconds")
    print("Setup script completed successfully.")


if __name__ == "__main__":
    main()