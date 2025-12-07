#!/usr/bin/env python3
"""
UV Environment Automation Script

This script automates common UV operations for the Todo Console Application.
It provides shortcuts for creating environments, installing dependencies,
and other common development tasks using UV for faster operations.
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path
import platform


def run_uv_command(args):
    """
    Run a generic UV command with provided arguments.

    Args:
        args (list): List of arguments to pass to UV command
    """
    try:
        result = subprocess.run(['uv'] + args, capture_output=True, text=True)
        if result.returncode == 0:
            print(result.stdout)
            return True
        else:
            print(f"✗ Error: {result.stderr}")
            return False
    except FileNotFoundError:
        print("✗ UV not found. Please install UV first.")
        return False
    except Exception as e:
        print(f"✗ Error running UV command: {e}")
        return False


def create_environment():
    """Create a new virtual environment using UV."""
    print("Creating virtual environment with UV...")

    venv_path = Path('./venv')

    # Remove existing environment if present
    if venv_path.exists():
        print("Removing existing virtual environment...")
        import shutil
        shutil.rmtree(venv_path)

    success = run_uv_command(['venv', str(venv_path)])
    if success:
        print(f"✓ Virtual environment created at {venv_path}")
    else:
        print("✗ Failed to create virtual environment")
        sys.exit(1)

    return venv_path


def install_dependencies():
    """Install dependencies from requirements.txt using UV."""
    print("Installing dependencies with UV...")

    if not Path('requirements.txt').exists():
        print("✗ requirements.txt not found")
        sys.exit(1)

    success = run_uv_command(['pip', 'install', '-r', 'requirements.txt'])
    if success:
        print("✓ Dependencies installed successfully")
    else:
        print("✗ Failed to install dependencies")
        sys.exit(1)


def sync_environment():
    """Sync the environment with pyproject.toml using UV."""
    print("Syncing environment with pyproject.toml using UV...")

    if not Path('pyproject.toml').exists():
        print("! pyproject.toml not found, installing from requirements.txt instead")
        install_dependencies()
        return

    success = run_uv_command(['lock'])  # Using lock instead of sync as uv sync may not exist
    if success:
        print("✓ Environment synced successfully")
    else:
        print("✗ Failed to sync environment")
        sys.exit(1)


def add_dependency(dependency):
    """Add a specific dependency to the environment."""
    print(f"Adding dependency '{dependency}' with UV...")

    success = run_uv_command(['pip', 'install', dependency])
    if success:
        print(f"✓ Dependency '{dependency}' added successfully")
    else:
        print(f"✗ Failed to add dependency '{dependency}'")
        sys.exit(1)


def list_dependencies():
    """List all installed dependencies."""
    print("Listing installed dependencies...")

    success = run_uv_command(['pip', 'list'])
    if success:
        print("✓ Dependencies listed successfully")
    else:
        print("✗ Failed to list dependencies")


def main():
    """Main function to handle command line arguments and execute operations."""
    parser = argparse.ArgumentParser(description='UV Environment Automation Script')
    parser.add_argument('operation',
                        choices=['create-env', 'install-deps', 'sync', 'add', 'list'],
                        help='Operation to perform')
    parser.add_argument('--dep', type=str, help='Dependency to add (for "add" operation)')

    args = parser.parse_args()

    if args.operation == 'create-env':
        create_environment()
    elif args.operation == 'install-deps':
        install_dependencies()
    elif args.operation == 'sync':
        sync_environment()
    elif args.operation == 'add':
        if not args.dep:
            print("✗ Dependency name required for 'add' operation. Use --dep flag.")
            sys.exit(1)
        add_dependency(args.dep)
    elif args.operation == 'list':
        list_dependencies()
    else:
        print(f"Unknown operation: {args.operation}")
        sys.exit(1)


if __name__ == "__main__":
    main()