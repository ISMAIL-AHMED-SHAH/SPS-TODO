#!/bin/bash
# Setup script for Unix-like systems (Linux/macOS)
# This script creates a virtual environment for the Todo Console Application

echo "Setting up the Todo Console Application environment..."
echo "Progress: [                    ] 0%"

# Check if Python 3.10+ is available
if ! python3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" &> /dev/null; then
    echo "Error: Python 3.10+ is not installed or not in PATH"
    echo "Found Python version: $(python3 --version 2>/dev/null || echo 'Not found')"
    exit 1
fi

echo "Python 3.10+ requirement satisfied"
echo "Progress: [|                   ] 5%"

# Check if virtual environment already exists and remove if needed (reset functionality)
if [ -d "./venv" ]; then
    echo "Existing virtual environment found at ./venv, removing..."
    rm -rf "./venv"
fi

echo "Progress: [||                  ] 10%"
# Check if 'uv' is available
if command -v uv &> /dev/null; then
    echo "Using 'uv' to create virtual environment..."
    echo "Progress: [|||                 ] 15%"
    uv venv "./venv"
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment using 'uv'"
        exit 10
    fi
else
    echo "Using 'venv' to create virtual environment..."
    echo "Progress: [|||                 ] 15%"
    python3 -m venv "./venv"
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment using 'venv'"
        exit 11
    fi
fi

echo "Progress: [||||                ] 20%"
# Activate the virtual environment
if [ -f "./venv/bin/activate" ]; then
    source "./venv/bin/activate"
    echo "Virtual environment activated"
else
    echo "Error: Virtual environment activation script not found"
    exit 12
fi

echo "Progress: [|||||               ] 25%"
# Install dependencies from requirements.txt
if [ -f "requirements.txt" ]; then
    echo "Installing dependencies from requirements.txt..."
    echo "Progress: [||||||              ] 30%"
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "Error: Failed to install dependencies"
        exit 13
    fi
    echo "Dependencies installed successfully"
    echo "Progress: [||||||||            ] 40%"
else
    echo "Warning: requirements.txt not found"
    echo "Progress: [||||||||            ] 40%"
fi

# Verify that the 'rich' library is correctly installed
echo "Progress: [|||||||||           ] 45%"
python -c "import rich" &> /dev/null
if [ $? -eq 0 ]; then
    echo "'rich' library is correctly installed in the virtual environment"
    echo "Progress: [||||||||||          ] 50%"
else
    echo "Error: 'rich' library not found in virtual environment"
    exit 14
fi

# Check for optional scripts directory and activation script
echo "Progress: [||||||||||||        ] 60%"
if [ -f "./scripts/activate_env.sh" ]; then
    echo "Generating activation scripts..."
    # If the script exists, call it with a flag to generate activation scripts
    ./scripts/activate_env.sh --generate-only 2>/dev/null || echo "Note: Activation script run completed with warnings"
elif [ -f "./scripts/generate_activation.sh" ]; then
    echo "Running activation script generator..."
    ./scripts/generate_activation.sh 2>/dev/null || echo "Note: Activation script generator completed with warnings"
fi

echo "Progress: [||||||||||||||      ] 70%"
# Create setup validation test
cat > validate_setup.py << 'EOF'
#!/usr/bin/env python3
"""
Simple validation script to verify that the setup was completed successfully.
"""

def check_environment():
    """Check if the virtual environment is correctly set up."""
    import sys
    import os

    print("Checking virtual environment setup...")

    # Check if we're in a virtual environment
    in_venv = (
        hasattr(sys, 'real_prefix') or
        (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    )

    if not in_venv:
        print("✗ Not in a virtual environment")
        return False

    # Check if required packages are installed
    try:
        import rich
        print("✓ 'rich' library correctly imported from virtual environment")
        return True
    except ImportError:
        print("✗ 'rich' library not found in virtual environment")
        return False

if __name__ == "__main__":
    success = check_environment()
    if success:
        print("✓ Setup validation passed!")
        sys.exit(0)
    else:
        print("✗ Setup validation failed!")
        sys.exit(1)
EOF

echo "Progress: [||||||||||||||||    ] 80%"
# Run validation
python validate_setup.py
val_result=$?
echo "Progress: [|||||||||||||||||   ] 85%"

# Cleanup validation script
rm -f validate_setup.py

if [ $val_result -ne 0 ]; then
    echo "✗ Setup validation failed"
    exit 15
fi

echo "Progress: [||||||||||||||||||  ] 90%"
echo "Setting up application entry points..."
# Create a simple entry point if not already present
if [ ! -f "src/todo_app.py" ] && [ ! -d "src" ]; then
    mkdir -p src/cli
    cat > src/todo_app.py << 'EOF'
"""
Sample Todo Application
"""
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

def main():
    console = Console()
    console.print("Welcome to the Todo Console Application!", style="bold green")
    console.print("Your environment is properly set up with the 'rich' library.")
    console.print("To get started, create a more complete application in this file.")

if __name__ == "__main__":
    main()
EOF
    echo "Created sample application entry point at src/todo_app.py"
fi

echo "Progress: [||||||||||||||||||| ] 95%"
echo "Virtual environment created successfully at ./venv"
echo "Progress: [||||||||||||||||||||] 100%"
echo "Setup completed successfully!"
echo ""
echo "To activate the environment in the future:"
echo "  source venv/bin/activate"
echo ""
echo "To run the application after activation:"
echo "  python src/todo_app.py"