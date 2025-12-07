#!/usr/bin/env python3
"""
Cleanup Script for Failed Setup Attempts

This script cleans up partial or failed setup attempts by removing incomplete
virtual environments and temporary files that may cause conflicts.

Handles cleanup of:
- Partially created virtual environments
- Temporary files created during setup
- Incomplete configuration files
"""

import sys
import shutil
import os
from pathlib import Path


def cleanup_failed_setup(venv_path=None, temp_files=None):
    """
    Clean up files and directories from failed setup attempts.
    
    Args:
        venv_path (str or Path): Path to the virtual environment to clean up
        temp_files (list): List of temporary files to remove
    """
    print("Performing cleanup of failed setup attempts...")
    
    # Default values
    if venv_path is None:
        venv_path = Path('./venv')
    if temp_files is None:
        temp_files = []
    
    # Clean up virtual environment if it exists
    if venv_path.exists():
        print(f"Removing incomplete virtual environment at {venv_path}...")
        try:
            shutil.rmtree(venv_path)
            print(f"✓ Removed virtual environment at {venv_path}")
        except Exception as e:
            print(f"⚠️  Warning: Could not remove virtual environment at {venv_path}: {e}")
            # On Windows, the venv directory might be locked, so we'll try a different approach
            if os.name == 'nt':  # Windows
                try:
                    os.system(f'rmdir /s /q "{venv_path}"')
                    print(f"✓ Removed virtual environment using system command")
                except Exception as e2:
                    print(f"⚠️  Warning: Could not remove virtual environment even with system command: {e2}")
    
    # Clean up temporary files
    for temp_file in temp_files:
        temp_path = Path(temp_file)
        if temp_path.exists():
            try:
                if temp_path.is_file():
                    os.remove(temp_path)
                    print(f"✓ Removed temporary file: {temp_path}")
                elif temp_path.is_dir():
                    shutil.rmtree(temp_path)
                    print(f"✓ Removed temporary directory: {temp_path}")
            except Exception as e:
                print(f"⚠️  Warning: Could not remove temporary file/directory {temp_path}: {e}")
    
    # Additional cleanup: remove common temporary files that might have been created during setup
    common_temp_files = [
        'validate_setup.py',
        'validate_setup.bat',
        'validate_setup.sh',
        'temp_script.bat',
        '*.log',
        '.pytest_cache/',
        '__pycache__/',
        '*.pyc'
    ]
    
    for pattern in common_temp_files:
        # This is a simplified cleanup - for specific files only
        if '*' not in pattern and '/' not in pattern:
            path = Path(pattern.rstrip('/'))
            if path.exists():
                try:
                    if path.is_file():
                        os.remove(path)
                        print(f"✓ Removed temporary file: {path}")
                    elif path.is_dir():
                        shutil.rmtree(path)
                        print(f"✓ Removed temporary directory: {path}")
                except Exception as e:
                    print(f"⚠️  Warning: Could not remove temporary file/directory {path}: {e}")
    
    print("Cleanup completed.")


def main():
    """Main function to handle cleanup based on command line arguments."""
    print("Running cleanup for failed setup attempts...")
    
    # Default cleanup paths
    venv_path = Path('./venv')
    temp_files = []
    
    # If specific paths are provided as arguments, use those instead
    if len(sys.argv) > 1:
        args = sys.argv[1:]
        if '--venv' in args:
            idx = args.index('--venv')
            if idx + 1 < len(args):
                venv_path = Path(args[idx + 1])
        
        if '--temp-files' in args:
            idx = args.index('--temp-files')
            if idx + 1 < len(args):
                temp_files = [Path(f) for f in args[idx + 1:]]
    
    cleanup_failed_setup(venv_path, temp_files)
    return 0


if __name__ == "__main__":
    sys.exit(main())