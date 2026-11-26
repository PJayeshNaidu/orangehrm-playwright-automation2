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
echo   Run Pipeline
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

:: Ask for scenario name
set /p SCENARIO="Enter scenario name (e.g., InitiatePartialRedemptionRequest): "

:: Validate scenario is not empty
if "%SCENARIO%"=="" (
    echo Error: Scenario name cannot be empty.
    pause
    exit /b 1
)

:: Construct and display the command
set "COMMAND=python run_pipeline.py --project %PROJECT_NAME% --scenario %SCENARIO% --mcp-url http://localhost:8000 --ts --start 2 --end 4 --llm azure"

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
