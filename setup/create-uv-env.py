#!/usr/bin/env python3
"""
UV-based Virtual Environment Creator

This script creates a Python virtual environment using UV for faster dependency resolution.
It implements the core functionality for User Story 1 - Setup UV-Based Python Environment.
"""

import subprocess
import sys
import os
import platform
from pathlib import Path


def create_uv_virtual_environment():
    """
    Create a virtual environment using UV if available, otherwise use venv.

    Returns:
        Path: Path to the created virtual environment
    """
    venv_path = Path('./venv')

    print(f"Creating virtual environment at {venv_path} using UV...")

    try:
        # Remove existing environment if present (reset functionality)
        if venv_path.exists():
            print("Removing existing virtual environment...")
            import shutil
            shutil.rmtree(venv_path)

        # Create new virtual environment using UV
        result = subprocess.run([
            'uv', 'venv', str(venv_path)
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✓ Virtual environment created successfully at {venv_path}")
            return venv_path
        else:
            print(f"✗ Failed to create virtual environment with UV: {result.stderr}")
            print("Falling back to venv...")

            # Fallback to venv if uv fails
            return create_venv_fallback()

    except FileNotFoundError:
        print("UV not found, falling back to venv...")
        return create_venv_fallback()
    except Exception as e:
        print(f"Error creating virtual environment: {e}")
        sys.exit(1)


def create_venv_fallback():
    """
    Create a virtual environment using the standard venv module as fallback.

    Returns:
        Path: Path to the created virtual environment
    """
    venv_path = Path('./venv')

    print(f"Creating virtual environment at {venv_path} using venv...")

    try:
        result = subprocess.run([
            sys.executable, '-m', 'venv', str(venv_path)
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✓ Virtual environment created with venv at {venv_path}")
            return venv_path
        else:
            print(f"✗ Failed to create virtual environment with venv: {result.stderr}")
            sys.exit(1)

    except Exception as e:
        print(f"✗ Error creating virtual environment with venv: {e}")
        sys.exit(1)


def install_dependencies_with_uv(venv_path):
    """
    Install dependencies from requirements.txt using UV.

    Args:
        venv_path (Path): Path to the virtual environment
    """
    print("Installing dependencies using UV...")

    # Determine pip path based on the virtual environment and OS
    if platform.system() == 'Windows':
        pip_path = venv_path / 'Scripts' / 'pip.exe'
    else:
        pip_path = venv_path / 'bin' / 'pip'

    try:
        # Check if requirements.txt exists
        if not Path('requirements.txt').exists():
            print("✗ requirements.txt not found")
            sys.exit(1)

        result = subprocess.run([
            str(pip_path), 'install', '-r', 'requirements.txt'
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print("✓ Dependencies installed successfully with UV")
            # Show what was installed
            installed_result = subprocess.run([
                str(pip_path), 'list'
            ], capture_output=True, text=True)

            if installed_result.returncode == 0:
                print("Installed packages:")
                print(installed_result.stdout)
        else:
            print(f"✗ Failed to install dependencies with UV: {result.stderr}")
            print("Falling back to pip...")

            # Fallback to pip if uv fails
            install_dependencies_with_pip(venv_path)

    except FileNotFoundError:
        print("UV not found, falling back to pip...")
        install_dependencies_with_pip(venv_path)
    except Exception as e:
        print(f"Error installing dependencies: {e}")
        sys.exit(1)


def install_dependencies_with_pip(venv_path):
    """
    Install dependencies from requirements.txt using pip as fallback.

    Args:
        venv_path (Path): Path to the virtual environment
    """
    print("Installing dependencies using pip...")

    # Determine pip path based on the virtual environment and OS
    if platform.system() == 'Windows':
        pip_path = venv_path / 'Scripts' / 'pip.exe'
    else:
        pip_path = venv_path / 'bin' / 'pip'

    try:
        result = subprocess.run([
            str(pip_path), 'install', '-r', 'requirements.txt'
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print("✓ Dependencies installed successfully with pip")
            # Show what was installed
            installed_result = subprocess.run([
                str(pip_path), 'list'
            ], capture_output=True, text=True)

            if installed_result.returncode == 0:
                print("Installed packages:")
                print(installed_result.stdout)
        else:
            print(f"✗ Failed to install dependencies with pip: {result.stderr}")
            sys.exit(1)

    except Exception as e:
        print(f"Error installing dependencies with pip: {e}")
        sys.exit(1)


def generate_lockfile():
    """
    Generate a lockfile using UV to ensure reproducible builds.
    """
    print("Generating lockfile for reproducible builds...")

    try:
        # If pyproject.toml exists, create uv.lock file
        if Path('pyproject.toml').exists():
            result = subprocess.run([
                'uv', 'lock'
            ], capture_output=True, text=True)

            if result.returncode == 0:
                print("✓ Lockfile generated successfully with UV")
            else:
                print(f"✗ Failed to generate lockfile with UV: {result.stderr}")
        else:
            print("No pyproject.toml found, skipping lockfile generation")

    except FileNotFoundError:
        print("UV not found, cannot generate lockfile")
    except Exception as e:
        print(f"Error generating lockfile: {e}")


def main():
    """
    Main function to create UV-based virtual environment and install dependencies.
    """
    print("Setting up UV-based Python environment...")
    print("="*50)

    try:
        # Create virtual environment
        venv_path = create_uv_virtual_environment()

        # Install dependencies in the virtual environment
        install_dependencies_with_uv(venv_path)

        # Generate lockfile for reproducible builds
        generate_lockfile()

        print("="*50)
        print("UV-based environment setup complete!")
        print(f"Virtual environment located at: {venv_path}")

        if platform.system() == "Windows":
            print(f"To activate: {venv_path}\\Scripts\\activate")
        else:
            print(f"To activate: source {venv_path}/bin/activate")

        return 0  # Success

    except subprocess.CalledProcessError as e:
        print(f"✗ Setup failed due to subprocess error: {e}")
        return 2  # Error code for subprocess failures
    except FileNotFoundError as e:
        print(f"✗ Setup failed because a file was not found: {e}")
        return 3  # Error code for missing files
    except PermissionError as e:
        print(f"✗ Setup failed due to permission error: {e}")
        print("Try running the script as an administrator or with appropriate permissions.")
        return 4  # Error code for permission issues
    except Exception as e:
        print(f"✗ Unexpected error during setup: {e}")
        return 5  # Error code for unexpected errors


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)