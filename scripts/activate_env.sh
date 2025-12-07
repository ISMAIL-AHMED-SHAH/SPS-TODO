#!/bin/bash
# Activation script for Unix-like systems (Linux/macOS)
# This script activates the virtual environment and optionally runs the application

VENV_PATH="./venv"
PYTHON_APP="../src/cli/cli_interface.py"  # Default application path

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

# If user wants to start developing, we can show a hint
echo ""
echo "For development, you can now run:"
echo "  python $PYTHON_APP"
echo "  or any other Python commands in this environment."