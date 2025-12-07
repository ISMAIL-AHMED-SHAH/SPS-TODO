#!/usr/bin/env python3
"""
Setup Validation Test Script

This script validates that the virtual environment setup was completed correctly
and that the environment is properly isolated with the correct dependencies installed.

The script performs the following checks:
1. Verifies the virtual environment directory exists
2. Confirms Python executable exists in the virtual environment
3. Checks that required dependencies are installed
4. Validates the isolation of the environment
5. Tests functionality of the installed dependencies
"""

import sys
import os
import subprocess
import platform
from pathlib import Path


def check_venv_exists():
    """Check if the virtual environment directory exists."""
    venv_path = Path('./venv')
    if venv_path.exists():
        print("[PASS] Virtual environment directory exists at ./venv")
        return True
    else:
        print("[FAIL] Virtual environment directory does not exist at ./venv")
        return False


def check_python_executable():
    """Check if the Python executable exists in the virtual environment."""
    if platform.system() == 'Windows':
        python_path = Path('./venv/Scripts/python.exe')
    else:
        python_path = Path('./venv/bin/python')

    if python_path.exists():
        print(f"[PASS] Python executable found at {python_path}")
        return True
    else:
        print(f"[FAIL] Python executable not found at {python_path}")
        return False


def check_dependencies_installed():
    """Check if required dependencies are installed in the virtual environment."""
    # Determine the Python executable path in the virtual environment
    if platform.system() == 'Windows':
        python_executable = Path('./venv/Scripts/python.exe')
    else:
        python_executable = Path('./venv/bin/python')

    # Check if 'rich' is installed
    try:
        result = subprocess.run([str(python_executable), '-c', 'import rich; print(rich.__version__)'],
                                capture_output=True, text=True, check=True)
        print(f"[PASS] 'rich' library is correctly installed (version: {result.stdout.strip()})")
        return True
    except subprocess.CalledProcessError:
        print("[FAIL] 'rich' library is not installed or cannot be imported")
        return False


def validate_environment_isolation():
    """Validate that the virtual environment is properly isolated."""
    # Determine the Python executable path in the virtual environment
    if platform.system() == 'Windows':
        python_executable = Path('./venv/Scripts/python.exe')
        pip_executable = Path('./venv/Scripts/pip')
    else:
        python_executable = Path('./venv/bin/python')
        pip_executable = Path('./venv/bin/pip')

    try:
        # Get the list of installed packages in the virtual environment
        result = subprocess.run([str(pip_executable), 'list'], 
                                capture_output=True, text=True, check=True)
        packages = result.stdout.strip().split('\n')[2:]  # Skip header lines
        package_names = [line.split()[0].lower() for line in packages if line.strip()]
        
        print(f"Found {len(package_names)} packages in virtual environment:")
        for pkg in sorted(package_names):
            print(f"  - {pkg}")
        
        # Check that basic packages are present (pip, setuptools, and our requirements)
        required_packages = ['pip', 'rich']
        missing_packages = [pkg for pkg in required_packages if pkg not in package_names]
        
        if not missing_packages:
            print("[PASS] All required packages are installed in the virtual environment")
            return True
        else:
            print(f"[FAIL] Missing required packages: {missing_packages}")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] Error checking installed packages: {e}")
        return False


def test_rich_functionality():
    """Test that the 'rich' library functions correctly in the virtual environment."""
    # Determine the Python executable path in the virtual environment
    if platform.system() == 'Windows':
        python_executable = Path('./venv/Scripts/python.exe')
    else:
        python_executable = Path('./venv/bin/python')

    # Test basic rich functionality
    try:
        test_code = '''
import sys
try:
    from rich.console import Console
    console = Console()
    console.print("Testing rich library functionality", style="bold blue")
    print("SUCCESS")  # This indicates the test passed
except ImportError as e:
    print(f"IMPORT_ERROR: {e}")
except Exception as e:
    print(f"RUNTIME_ERROR: {e}")
'''
        result = subprocess.run([str(python_executable), '-c', test_code],
                                capture_output=True, text=True, check=True)
        
        if "SUCCESS" in result.stdout:
            print("[PASS] 'rich' library functionality test passed")
            return True
        else:
            print(f"[FAIL] 'rich' library functionality test failed: {result.stdout.strip()}")
            return False
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] Error running rich functionality test: {e}")
        return False


def main():
    """Main validation function."""
    print("Setup Validation Test")
    print("=" * 50)
    
    tests = [
        ("Virtual Environment Existence", check_venv_exists),
        ("Python Executable", check_python_executable),
        ("Dependencies Installation", check_dependencies_installed),
        ("Environment Isolation", validate_environment_isolation),
        ("Rich Library Functionality", test_rich_functionality),
    ]
    
    results = []
    
    for test_name, test_function in tests:
        print(f"\nRunning: {test_name}")
        result = test_function()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("Validation Summary:")
    
    passed = 0
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All validation tests passed! Setup is correct.")
        return True
    else:
        print("❌ Some validation tests failed. Please check the setup.")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)