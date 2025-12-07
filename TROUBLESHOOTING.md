# Troubleshooting Guide for Todo Console Application Setup

This guide addresses common issues encountered during the setup and operation of the Todo Console Application.

## Common Setup Issues

### Python Version Issues

**Issue**: "Error: Python 3.10 or higher is required"  
**Solution**: 
- Ensure Python 3.10 or higher is installed
- For Unix systems: `python3 --version`
- For Windows: `python --version`
- Upgrade Python from https://python.org if needed

### Permission Errors

**Issue**: "Permission denied" or "Access is denied" during virtual environment creation  
**Solutions**:
- **Unix-like systems**: 
  - Run with elevated privileges: `sudo python setup/setup.py` (not recommended)
  - Better: ensure you have write permissions in the project directory
- **Windows**:
  - Run Command Prompt as Administrator (if needed)
  - Ensure no terminals are using the venv directory

### Virtual Environment Tool Issues

**Issue**: 'uv' not found or fails to create environment  
**Solution**:
- The setup automatically falls back to 'venv' when 'uv' is unavailable
- To install 'uv': `pip install uv`
- Both 'uv' and 'venv' provide equivalent functionality for this project

### Dependency Installation Failures

**Issue**: "Error installing dependencies" or "Failed to install requirements"  
**Solutions**:
- Check internet connectivity
- Verify the `requirements.txt` file exists and is accessible  
- If using a corporate firewall/proxy: `pip install --proxy <proxy_url> -r requirements.txt`

## Environment Activation Issues

### Activation Script Problems

**Issue**: Activation script doesn't properly activate the environment  
**Solutions**:
- **Unix-like systems**: Ensure the script is executable: `chmod +x scripts/activate_env.sh`
- Run activation with: `source scripts/activate_env.sh` rather than `./scripts/activate_env.sh`
- **Windows**: Run from Command Prompt, not PowerShell (unless compatibility is enabled)

### Dependencies Not Available After Activation

**Issue**: 'rich' library or other dependencies not found in activated environment  
**Solutions**:
- Verify the virtual environment is actually activated (should see `(venv)` prefix in prompt)
- Check that dependencies were installed in the correct environment: `pip list`
- Retry setup: `python setup/setup.py`

## Application Execution Issues

### Module Import Errors

**Issue**: "ModuleNotFoundError" when running the application  
**Solutions**:
- Ensure the virtual environment is activated
- Verify dependencies are installed: `pip list`
- Check that you're running the command from the correct directory

### Application Not Found

**Issue**: Todo application script not found when running activation scripts  
**Explanation**: 
- This is expected during initial setup since the main application doesn't exist yet
- The setup and activation scripts are designed to work before the main application is implemented
- After implementing the main application, run it with: `python src/cli/cli_interface.py`

## Platform-Specific Issues

### Windows Issues

- **Git Bash**: Use native Command Prompt for setup if issues occur with git bash
- **PowerShell**: Some batch scripts may not run correctly in PowerShell, use Command Prompt
- **Antivirus**: Some antivirus programs block virtual environment creation; temporarily disable or add exception

### Unix-like Systems (macOS/Linux)

- **Homebrew Python**: Make sure Homebrew's Python is in PATH before system Python
- **System Integrity Protection** (macOS): This shouldn't affect local virtual environments
- **Shell Compatibility**: Scripts are written for bash, may need adjustments for other shells

## Performance Issues

### Long Setup Times

**Issue**: Setup taking more than 2 minutes  
**Solutions**:
- Check internet connection (dependency downloads)
- Verify no network throttling is occurring
- Retry setup to see if it was a temporary issue
- The setup should complete within 2 minutes under normal conditions

## Memory & Resource Considerations

### In-Memory Only Design

**Explanation**:
- This application uses in-memory storage only
- All tasks will be lost when the application exits
- This is intentional design to focus on core functionality without persistence complexity

## Unicode Support

### Character Encoding Issues

**Issue**: Problems with special characters in task titles/descriptions  
**Explanation**:
- The application fully supports Unicode characters
- If you encounter encoding issues, ensure your terminal supports UTF-8
- On Windows Command Prompt: Use 'chcp 65001' to set UTF-8 code page

## Recovery Procedures

### Complete Environment Reset

If you need to reset the environment completely:
1. Remove the virtual environment: `rm -rf ./venv` (Unix) or `rmdir /s /q .\venv` (Windows)
2. Run the setup again: `python setup/setup.py`

### Failed Setup Recovery

The setup script has built-in cleanup functionality, but if issues persist:
1. Manually remove the venv directory
2. Run setup again from a fresh terminal

## Getting Help

### When to Seek Help

- If none of the troubleshooting steps resolve your issue
- If you encounter an error not covered in this guide
- If you experience security-related issues

### How to Report Issues

When reporting issues, include:
1. Your operating system and version
2. Your Python version (`python --version`)
3. The exact command you ran
4. The full error message
5. Steps you've already tried to resolve the issue