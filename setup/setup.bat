@echo off
rem Setup script for Windows systems
rem This script creates a virtual environment for the Todo Console Application
rem Implements consistent error code reporting across all scripts

echo Setting up the Todo Console Application environment...
echo Progress: [                    ] 0%

rem Check if Python 3.10+ is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: python is not installed or not in PATH
    exit /b 1
)

for /f "usebackq tokens=2" %%i in (`python --version 2^>^&1`) do set PYTHON_VERSION=%%i
echo Python version installed: %PYTHON_VERSION%

rem Extract major.minor version
for /f "delims=. tokens=1,2" %%a in ("%PYTHON_VERSION%") do (
    set MAJOR=%%a
    set MINOR=%%b
)

rem Check if version is at least 3.10
if %MAJOR% lss 3 (
    echo Error: Python major version is less than required
    exit /b 21
)
if %MAJOR% equ 3 (
    if %MINOR% lss 10 (
        echo Error: Python version is %PYTHON_VERSION%, but at least 3.10 is required
        exit /b 21
    )
)

echo Python version check passed: %MAJOR%.%MINOR%
echo Progress: [|                   ] 5%

rem Check if virtual environment already exists and remove if needed (reset functionality)
if exist ".\venv" (
    echo Existing virtual environment found at .\venv, removing...
    rmdir /s /q ".\venv" >nul 2>&1
    if errorlevel 1 (
        echo Warning: Could not remove existing virtual environment at .\venv
        echo Trying alternative removal method...
        powershell -Command "Remove-Item -Recurse -Force .\venv" 2>nul
        if errorlevel 1 (
            echo Error: Could not remove existing virtual environment at .\venv
            exit /b 22
        )
    )
)

rem Check if 'uv' is available
echo Progress: [||                  ] 10%
uv --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Using 'uv' to create virtual environment...
    uv venv ".\venv"
    if %errorlevel% neq 0 (
        echo Error: Failed to create virtual environment using 'uv'
        exit /b 23
    )
) else (
    echo Using 'venv' to create virtual environment...
    python -m venv ".\venv"
    if %errorlevel% neq 0 (
        echo Error: Failed to create virtual environment using 'venv'
        exit /b 24
    )
)

echo Progress: [||||                ] 20%
rem Activate the virtual environment
if exist ".\venv\Scripts\activate.bat" (
    call ".\venv\Scripts\activate.bat"
) else (
    echo Error: Virtual environment activation script not found at .\venv\Scripts\activate.bat
    exit /b 25
)

echo Progress: [|||||               ] 25%
rem Install dependencies from requirements.txt
if exist "requirements.txt" (
    echo Installing dependencies from requirements.txt...
    echo Progress: [||||||              ] 30%
    python -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo Error: Failed to install dependencies
        exit /b 26
    )
    echo Dependencies installed successfully
    echo Progress: [||||||||            ] 40%
) else (
    echo Warning: requirements.txt not found
    echo Progress: [||||||||            ] 40%
)

rem Verify that the 'rich' library is correctly installed
echo Progress: [|||||||||           ] 45%
python -c "import rich" >nul 2>&1
if %errorlevel% equ 0 (
    echo 'rich' library is correctly installed in the virtual environment
    echo Progress: [||||||||||          ] 50%
) else (
    echo Error: 'rich' library not found in virtual environment
    exit /b 27
)

rem Check for optional scripts directory and activation script
echo Progress: [||||||||||||        ] 60%
if exist ".\scripts\activate_env.bat" (
    echo Generating activation scripts...
    rem If the script exists, call it with a flag to generate activation scripts
    call ".\scripts\activate_env.bat" --generate-only 2>nul
) else if exist ".\scripts\generate_activation.bat" (
    echo Running activation script generator...
    call ".\scripts\generate_activation.bat" 2>nul
)

echo Progress: [||||||||||||||      ] 70%
rem Create setup validation script
echo Validating setup and testing environment isolation...
(
echo @echo off
echo rem Simple validation script to verify that the setup was completed successfully.
echo.
echo echo Checking virtual environment setup...
echo.
echo rem Check if we're in a virtual environment
echo if not defined VIRTUAL_ENV (
echo     echo Error: Not in a virtual environment
echo     exit /b 30
echo )
echo.
echo rem Check if required packages are installed
echo python -c "import rich" ^>nul 2^>&1
echo if errorlevel 1 (
echo     echo Error: 'rich' library not found in virtual environment
echo     exit /b 31
echo )
echo.
echo echo Success: Setup validation passed.
echo exit /b 0
) > validate_setup.bat

echo Progress: [||||||||||||||||    ] 80%
rem Run validation
call validate_setup.bat
set VAL_RESULT=%errorlevel%
echo Progress: [|||||||||||||||||   ] 85%

rem Cleanup validation script
del /q validate_setup.bat

if %VAL_RESULT% neq 0 (
    echo Error: Setup validation failed with code %VAL_RESULT%
    exit /b 28
)

echo Progress: [||||||||||||||||||  ] 90%
echo Setting up application entry points...
rem Create a simple entry point if not already present
if not exist "src\todo_app.py" (
    if not exist "src" (
        mkdir src 2>nul
        if errorlevel 1 (
            echo Warning: Could not create src directory
        )
    )
    if not exist "src\cli" (
        mkdir src\cli 2>nul
        if errorlevel 1 (
            echo Warning: Could not create src\cli directory
        )
    )
    (
        echo import sys
        echo.
        echo try:
        echo     from rich.console import Console
        echo     from rich.table import Table
        echo     from rich.prompt import Prompt
        echo.
        echo     def main^(\):
        echo         console = Console^(\)
        echo         console.print^("Welcome to the Todo Console Application!"^, style="bold green"^)
        echo         console.print^("Your environment is properly set up with the 'rich' library."^)
        echo         console.print^("To get started, create a more complete application in this file."^)
        echo.
        echo     if __name__ == "__main__":
        echo         main^(\)
        echo.
        echo except ImportError as e:
        echo     print^("Error: Missing required dependency: {e}"^)
        echo     sys.exit^(1^)
    ) > "src\todo_app.py"
    if exist "src\todo_app.py" (
        echo Created sample application entry point at src\todo_app.py
    ) else (
        echo Warning: Could not create sample application entry point
    )
)

echo Progress: [||||||||||||||||||| ] 95%
echo Virtual environment created successfully at .\venv
echo Progress: [||||||||||||||||||||] 100%
echo Setup completed successfully!
echo.
echo To activate the environment in the future:
echo   .\venv\Scripts\activate
echo.
echo To run the application after activation:
echo   python src\todo_app.py

rem Exit with success code
exit /b 0