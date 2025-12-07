@echo off
setlocal

set "VENV_PATH=..\\venv"
set "PYTHON_APP=..\\src\\cli\\cli_interface.py"  <!-- Default application path -->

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

REM If user wants to start developing, show a hint
echo.
echo For development, you can now run:
echo.  python %PYTHON_APP%
echo.  or any other Python commands in this environment.

pause