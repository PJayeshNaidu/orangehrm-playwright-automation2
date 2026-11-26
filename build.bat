@echo off
setlocal EnableDelayedExpansion

echo ============================================================
echo  QE Scripts Generator — Nuitka Build
echo ============================================================
echo.

:: ── Prerequisites check ──────────────────────────────────────────────────────
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Install Python 3.8+ and add to PATH.
    pause & exit /b 1
)

python -c "import nuitka" >nul 2>&1
if errorlevel 1 (
    echo Installing Nuitka and ordered-set...
    pip install nuitka ordered-set
    if errorlevel 1 (
        echo ERROR: Failed to install Nuitka.
        pause & exit /b 1
    )
)

python -c "import rich, questionary" >nul 2>&1
if errorlevel 1 (
    echo Installing TUI dependencies...
    pip install rich questionary
)

:: ── Clean previous build (only when --clean is passed) ──────────────────────
:: Default: incremental build — reuses menu.build/ cache and lets Nuitka
:: update dist/ in-place.  Use "build.bat --clean" for a full rebuild.
set CLEAN_BUILD=0
for %%a in (%*) do if "%%a"=="--clean" set CLEAN_BUILD=1

if %CLEAN_BUILD%==1 (
    if exist "dist" (
        echo Cleaning previous dist/ directory...
        rmdir /s /q dist
    )
    if exist "menu.build" (
        echo Cleaning build cache...
        rmdir /s /q menu.build
    )
) else (
    echo Incremental build — reusing cache. Use "build.bat --clean" for a full rebuild.
    :: Check if the exe is currently running (locked files would cause errors)
    if exist "dist\menu.dist\QEScriptsGenerator.exe" (
        2>nul (>>dist\menu.dist\QEScriptsGenerator.exe echo off) && (
            rem File is not locked, safe to proceed
        ) || (
            echo.
            echo ERROR: QEScriptsGenerator.exe is currently running or locked.
            echo        Close it before building.
            pause & exit /b 1
        )
    )
)

:: ── Nuitka compilation ───────────────────────────────────────────────────────
echo.
echo Building QEScriptsGenerator.exe with Nuitka (standalone mode)...
echo This may take 5-15 minutes on first run.
echo.

set BUILD_START=%time%

python -m nuitka ^
  --standalone ^
  --assume-yes-for-downloads ^
  --windows-console-mode=force ^
  --jobs=%NUMBER_OF_PROCESSORS% ^
  --include-package=src ^
  --include-package=rich ^
  --include-package=questionary ^
  --include-package=jinja2 ^
  --include-package=openai ^
  --include-package=requests ^
  --include-package-data=jinja2 ^
  --nofollow-import-to=lancedb ^
  --nofollow-import-to=PIL ^
  --nofollow-import-to=numpy ^
  --nofollow-import-to=pyarrow ^
  --nofollow-import-to=pandas ^
  --nofollow-import-to=streamlit ^
  --nofollow-import-to=tiktoken ^
  --include-data-dir=templates=templates ^
  --include-data-dir=prompts=prompts ^
  --include-data-dir=engine=engine ^
  --include-data-files=codegen_with_screenshots.js=codegen_with_screenshots.js ^
  --include-data-files=tsconfig.json=tsconfig.json ^
  --include-data-files=package.json=package.json ^
  --include-data-files=package-lock.json=package-lock.json ^
  --include-module=run_pipeline ^
  --include-module=cleanup_raw_logs ^
  --include-module=create_scenario_notes ^
  --include-module=extract_gherkin ^
  --include-module=move_to_src ^
  --include-module=pipeline_safe_cleanup ^
  --include-module=llm_config_validate ^
  --include-module=validate_azure_config ^
  --include-module=generate_API_features ^
  --include-module=create_execution_plan_config ^
  --output-filename=QEScriptsGenerator.exe ^
  --output-dir=dist ^
  menu.py

if errorlevel 1 (
    echo.
    echo ERROR: Nuitka build failed. Check output above.
    pause & exit /b 1
)

:: ── Post-build: assemble distribution package ────────────────────────────────
echo.
echo Assembling distribution package...

set DIST_EXE=dist\menu.dist
if not exist "%DIST_EXE%" set DIST_EXE=dist\QEScriptsGenerator.dist

:: Copy config template (strip any real keys — user must fill in)
if not exist "%DIST_EXE%\config" mkdir "%DIST_EXE%\config"
if exist "config\llm_config.json" (
    copy "config\llm_config.json" "%DIST_EXE%\config\llm_config.json" >nul
    echo Copied config template to dist. IMPORTANT: Rename to llm_config.json and add API keys.
)
if exist "config\runtime_config.json" (
    copy "config\runtime_config.json" "%DIST_EXE%\config\runtime_config.json" >nul
)

:: Copy the install helper
copy "dist_install.bat" "%DIST_EXE%\install.bat" >nul 2>&1

:: ── Ship the client-editable llm_client override ─────────────────────────────
:: The full LLM implementation is compiled in as the default; this loose copy in
:: overrides\ lets the client change LLM logic WITHOUT a rebuild (loaded at runtime
:: by src\llm_client.py).  Delete the file on the client to revert to the default.
if not exist "%DIST_EXE%\overrides" mkdir "%DIST_EXE%\overrides"
copy "src\_llm_client_impl.py" "%DIST_EXE%\overrides\llm_client.py" >nul
copy "docs\overrides_README.md" "%DIST_EXE%\overrides\README.md" >nul 2>&1
echo Shipped editable llm_client to %DIST_EXE%\overrides\llm_client.py

:: Remove auto-bundled sample/test data that shouldn't be in the dist
if exist "%DIST_EXE%\test_app" (
    echo Removing bundled test_app sample data...
    rmdir /s /q "%DIST_EXE%\test_app"
)
if exist "%DIST_EXE%\prompt_logs" (
    echo Removing bundled prompt_logs...
    rmdir /s /q "%DIST_EXE%\prompt_logs"
)

:: ── Bundle the matching Playwright browser into the dist (offline support) ────
:: Client machines block Playwright's CDN, so ship Firefox INSIDE the dist and
:: reference it at runtime via PLAYWRIGHT_BROWSERS_PATH (set in menu.py).  The
:: revision is whatever node_modules\playwright (1.56.1) pins, so it always
:: matches the recorder's require('playwright').  Downloads ~90MB once, here.
echo.
echo Bundling Playwright Firefox into the dist (downloads ~90MB on this build machine)...
set "PLAYWRIGHT_BROWSERS_PATH=%CD%\%DIST_EXE%\ms-playwright"
call npx --no-install playwright install firefox
if errorlevel 1 (
    echo ERROR: Failed to bundle Firefox. This BUILD machine needs internet to cdn.playwright.dev.
    set "PLAYWRIGHT_BROWSERS_PATH="
    pause & exit /b 1
)
set "PLAYWRIGHT_BROWSERS_PATH="
echo Firefox bundled at %DIST_EXE%\ms-playwright

:: ── Calculate build duration ─────────────────────────────────────────────────
set BUILD_END=%time%
:: Convert start time to centiseconds
for /f "tokens=1-4 delims=:." %%a in ("%BUILD_START%") do (
    set /a "START_CS=(((%%a*60)+1%%b %% 100)*60+1%%c %% 100)*100+1%%d %% 100"
)
:: Convert end time to centiseconds
for /f "tokens=1-4 delims=:." %%a in ("%BUILD_END%") do (
    set /a "END_CS=(((%%a*60)+1%%b %% 100)*60+1%%c %% 100)*100+1%%d %% 100"
)
set /a ELAPSED_CS=END_CS-START_CS
if %ELAPSED_CS% lss 0 set /a ELAPSED_CS+=8640000
set /a ELAPSED_MIN=ELAPSED_CS/6000
set /a ELAPSED_SEC=(ELAPSED_CS%%6000)/100

echo.
echo ============================================================
echo  Build complete!  (took %ELAPSED_MIN%m %ELAPSED_SEC%s)
echo.
echo  Distribution folder: %DIST_EXE%\
echo  Executable:          %DIST_EXE%\QEScriptsGenerator.exe
echo.
echo  Next steps for distribution:
echo    1. Open %DIST_EXE%\config\llm_config.json
echo    2. Add API keys and rename to llm_config.json
echo    3. Run install.bat on target machine (installs Node/Playwright)
echo    4. Double-click QEScriptsGenerator.exe to launch the menu
echo ============================================================
echo.

pause
