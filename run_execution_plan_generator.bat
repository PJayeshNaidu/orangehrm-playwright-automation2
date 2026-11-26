@echo off
setlocal enabledelayedexpansion

:: Set the absolute path to the project root
set "PROJECT_ROOT=c:\qa-coverage-ai\mss-qe-scripts-generator-workflow"

:: Change to the project directory
cd /d "%PROJECT_ROOT%"

:: Activate the virtual environment
if exist "%PROJECT_ROOT%\venv\Scripts\activate.bat" (
    call "%PROJECT_ROOT%\venv\Scripts\activate.bat"
    echo Virtual environment activated.
) else (
    echo Warning: Virtual environment not found at %PROJECT_ROOT%\venv
    echo Continuing without venv...
)

echo.
echo ========================================
echo   Execution Plan Generator
echo ========================================
echo.

:: Ask for project name
set /p PROJECT_NAME="Enter project name (e.g., icn_demo): "

:: Validate project name is not empty
if "%PROJECT_NAME%"=="" (
    echo Error: Project name cannot be empty.
    pause
    exit /b 1
)

:: Ask for config file name
set /p CONFIG_NAME="Enter config name (e.g., login_nav_redeempartial_logout): "

:: Validate config name is not empty
if "%CONFIG_NAME%"=="" (
    echo Error: Config name cannot be empty.
    pause
    exit /b 1
)

:: Construct and display the command
set "COMMAND=python src/execution_plan_generator.py --project %PROJECT_NAME% --config config_%CONFIG_NAME%.json"

echo.
echo ----------------------------------------
echo Working directory: %CD%
echo Running command:
echo %COMMAND%
echo ----------------------------------------
echo.

:: Execute the command
%COMMAND%

echo.
echo ========================================
echo   Execution Complete
echo ========================================
pause
