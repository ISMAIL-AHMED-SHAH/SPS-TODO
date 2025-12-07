#!/usr/bin/env python3
"""
UV Installation Checker

This script checks if the 'uv' tool is installed on the system and provides
installation instructions if it's not available.
"""

import subprocess
import sys
import platform


def check_uv_installed():
    """
    Check if 'uv' is installed on the system.

    Returns:
        bool: True if uv is installed, False otherwise
    """
    try:
        result = subprocess.run(['uv', '--version'],
                                capture_output=True,
                                text=True,
                                check=False)
        if result.returncode == 0:
            print(f"✓ UV is installed: {result.stdout.strip()}")
            return True
        else:
            print("✗ UV is not installed or not in PATH")
            return False
    except FileNotFoundError:
        print("✗ UV is not installed or not in PATH")
        return False
    except Exception as e:
        print(f"✗ Error checking for UV: {e}")
        return False


def get_installation_instructions():
    """
    Get platform-specific installation instructions for 'uv'.

    Returns:
        str: Installation instructions for the current platform
    """
    current_platform = platform.system().lower()

    if current_platform == "windows":
        return """
To install UV on Windows:
1. Using winget: `winget install astral-sh.uv`
2. Using cargo: `cargo install uv`
3. Download from releases: https://github.com/astral-sh/uv/releases
"""
    elif current_platform in ["darwin", "linux"]:
        return f"""
To install UV on {platform.system()}:
1. Using curl: `curl -LsSf https://astral.sh/uv/install.sh | sh`
2. Using pip: `pip install uv`
3. Using cargo: `cargo install uv`
4. Download from releases: https://github.com/astral-sh/uv/releases
"""
    else:
        return """
To install UV:
1. Using pip: `pip install uv`
2. Using cargo: `cargo install uv`
3. Download from releases: https://github.com/astral-sh/uv/releases
"""


def main():
    """Main function to check UV installation and provide instructions if needed."""
    print("Checking for UV installation...")

    if check_uv_installed():
        print("\nUV is ready to use for managing Python environments.")
        return 0
    else:
        print("\nUV is required for this project but not found.")
        print(get_installation_instructions())
        return 1


if __name__ == "__main__":
    sys.exit(main())