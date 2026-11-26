# Set the absolute path to the project root
$PROJECT_ROOT = "c:\qa-coverage-ai\mss-qe-scripts-generator-workflow"

# Change to the project directory
Set-Location -Path $PROJECT_ROOT

Write-Host ""
Write-Host "========================================"
Write-Host "  Playwright Runner from Execution Plan"
Write-Host "========================================"
Write-Host ""

# Ask for project name
$PROJECT_NAME = Read-Host "Enter project name (e.g., icn_demo)"

# Validate project name is not empty
if ([string]::IsNullOrWhiteSpace($PROJECT_NAME)) {
    Write-Host "Error: Project name cannot be empty." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Ask for execution plan name
$PLAN_NAME = Read-Host "Enter execution plan name (e.g., login_nav_logout)"

# Validate plan name is not empty
if ([string]::IsNullOrWhiteSpace($PLAN_NAME)) {
    Write-Host "Error: Execution plan name cannot be empty." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Construct the full path to the execution plan
$EXECUTION_PLAN = "$PROJECT_NAME/execution_plans/execution_plan_$PLAN_NAME.json"
$FULL_PATH = Join-Path $PROJECT_ROOT "$PROJECT_NAME\execution_plans\execution_plan_$PLAN_NAME.json"

# Check if the execution plan file exists
if (-not (Test-Path $FULL_PATH)) {
    Write-Host ""
    Write-Host "Error: Execution plan file not found!" -ForegroundColor Red
    Write-Host "Looking for: $FULL_PATH" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "----------------------------------------"
Write-Host "Working directory: $(Get-Location)"
Write-Host "Running command:"
Write-Host "npx ts-node engine/runner/playwright_runner_from_plan.ts $EXECUTION_PLAN" -ForegroundColor Cyan
Write-Host "----------------------------------------"
Write-Host ""

# Execute the command
npx ts-node engine/runner/playwright_runner_from_plan.ts $EXECUTION_PLAN

Write-Host ""
Write-Host "========================================"
Write-Host "  Execution Complete"
Write-Host "========================================"
Read-Host "Press Enter to exit"
