@echo off
setlocal

echo ============================================================
echo  MSS QE Scripts Generator — First-Run Setup
echo ============================================================
echo.

:: Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH.
    echo Please install the LTS version from: https://nodejs.org
    pause & exit /b 1
)
echo Node.js found:
node --version

:: Install Node dependencies deterministically from package-lock.json.
:: npm ci installs EXACTLY the locked versions (it ignores caret ranges), so the
:: playwright package can never drift away from the browser revision we install
:: below.  Falls back to npm install only if the lockfile is somehow missing.
echo.
echo Installing Node.js dependencies (this may take a minute)...
if exist "package-lock.json" (
    call npm ci
) else (
    echo WARNING: package-lock.json missing - falling back to npm install ^(versions may drift^).
    call npm install
)
if errorlevel 1 (
    echo ERROR: dependency install failed. Check your internet connection.
    pause & exit /b 1
)
echo Dependencies installed.

:: Playwright browser: prefer the copy bundled inside the dist (works offline).
:: build.bat installs Firefox into ms-playwright\, and menu.py points
:: PLAYWRIGHT_BROWSERS_PATH there at runtime, so locked-down client machines that
:: block cdn.playwright.dev need no browser download.  Fall back to a download
:: only if the bundle is somehow absent (e.g. a dev build).
echo.
if exist "ms-playwright\" (
    echo Using bundled Playwright Firefox ^(ms-playwright\^) - no download needed.
) else (
    echo No bundled browser found; downloading matching Firefox into ms-playwright\ ...
    set "PLAYWRIGHT_BROWSERS_PATH=%~dp0ms-playwright"
    call npx --no-install playwright install firefox
    if errorlevel 1 (
        echo ERROR: No bundled browser present and the download failed.
        echo        This machine may block cdn.playwright.dev. Rebuild the dist on a
        echo        machine WITH internet ^(build.bat bundles Firefox^), then copy it here.
        pause & exit /b 1
    )
    echo Playwright browser installed into ms-playwright\.
)

:: Config reminder
echo.
if not exist "config\llm_config.json" (
    if exist "config\llm_config.template.json" (
        echo ACTION REQUIRED:
        echo   1. Open config\llm_config.template.json
        echo   2. Add your API keys
        echo   3. Rename the file to config\llm_config.json
        echo.
    )
)

echo ============================================================
echo  Setup complete! Run QEScriptsGenerator.exe to start.
echo ============================================================
echo.
pause
