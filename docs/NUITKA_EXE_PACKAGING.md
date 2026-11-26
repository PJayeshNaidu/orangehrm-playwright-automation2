# Nuitka Executable Packaging — Technical Documentation

This document describes all changes, new files, and design decisions involved in packaging the
`mss-qe-scripts-generator-workflow` repository as a standalone Windows executable using
[Nuitka](https://nuitka.net/).

---

## Table of Contents

1. [Motivation](#motivation)
2. [Architecture Overview](#architecture-overview)
3. [New Files Created](#new-files-created)
4. [Modified Files](#modified-files)
5. [The Module Dispatch Problem](#the-module-dispatch-problem)
6. [How the Direct Dispatch Pattern Works](#how-the-direct-dispatch-pattern-works)
7. [Build Process](#build-process)
8. [Distribution & First-Run Setup](#distribution--first-run-setup)
9. [Troubleshooting](#troubleshooting)

---

## Motivation

- **Source code protection**: The tool needs to be distributed without exposing Python source code. Nuitka compiles Python to native C, producing a binary that requires IDA Pro-level expertise to reverse-engineer (unlike PyInstaller, which stores extractable `.pyc` files).
- **Single distributable**: End users receive a single folder (`menu.dist/`) containing the exe and all dependencies — no Python installation required on the target machine.
- **Preserved workflow**: The existing six-mode pipeline (Learn → Inspect → Model → Assert → Generate → Evolve) must work identically inside the exe.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│  QEScriptsGenerator.exe  (compiled from menu.py)                │
│                                                                 │
│  Invocation mode 1:  exe  (no args)                             │
│    → Shows interactive TUI menu (Rich + Questionary)            │
│    → User selects action → calls module main() directly         │
│                                                                 │
│  Invocation mode 2:  exe -m src.module arg1 arg2                │
│    → Dispatches to src/module.py::main() via importlib          │
│    → Enables orchestrator subprocess chains to work inside exe  │
│                                                                 │
│  Non-Python commands (node, npx):                               │
│    → Still run as real subprocesses (unchanged)                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## New Files Created

### 1. `menu.py` — Interactive TUI Entry Point & Module Dispatcher

**Purpose**: The single entry point compiled into the exe. Serves two roles:

**Role A — Module Dispatch** (lines 29–56):
When invoked as `exe -m src.some_module --arg value`, it imports the module via
`importlib.import_module()` and calls its `main()` function. This is critical because
the orchestrators (`e2e_orchestrator.py`, `e2e_workflow_orchestrator.py`) build commands
like `[sys.executable, "-m", "src.X", ...]`. Inside the Nuitka exe, `sys.executable`
points to the exe itself, so these commands route back into the exe and hit this
dispatch path.

**Role B — TUI Menu** (lines 58–555):
When invoked with no `-m` flag, it displays an interactive menu using Rich (styled
terminal UI) and Questionary (interactive prompts). The menu provides:

| Menu Option | Description | Module Called |
|---|---|---|
| 1. New Project Setup | Scaffold a new project directory | `src.platform_setup.main()` |
| 2. Run Full Pipeline | Inspect → Generate in sequence | `run_pipeline.main()` |
| 3. Run Individual Mode | Pick one of Learn/Inspect/Model/Assert/Generate/Evolve | `src.e2e_orchestrator.main()` |
| 4. Utilities | Clean logs, extract Gherkin, move to src | Various utility modules |
| 5. Launch Chatbot | Start Streamlit chatbot UI | `streamlit` subprocess |
| 6. Run Tests | Cucumber or Playwright via execution plans | `node`/`npx` subprocess |
| 7. Configuration | Validate LLM/Azure config, generate execution plans | Validation modules |
| 8. Exit | Close the application | — |

**Key helper functions in menu.py**:

- `_try_module_dispatch()` — The `-m` flag handler. Rewrites `sys.argv` so the target
  module's `argparse` sees only its own arguments, then calls `mod.main()`.
- `_call_main(fn, args)` — Safely calls any module's `main()` by patching `sys.argv`,
  catching `SystemExit` and `Exception`, and logging errors to `qe_error.log`.
- `_log_error(context, tb)` — Appends error tracebacks to `qe_error.log` next to the exe.
  This is essential because the exe runs in a CMD window that closes on crash — without
  this, errors would be lost.
- `_resolve_cmd(name)` — Uses `shutil.which()` to resolve commands like `npx` to their
  full `.cmd` path on Windows (required because `subprocess.Popen` without `shell=True`
  cannot find `.cmd` files via PATH).
- `_stream_subprocess(cmd, ...)` — Runs external commands (node, npx, streamlit) with
  live output streaming to the Rich console.
- `_discover_execution_plans(project_dir)` — Scans for `.json` files in
  `<project>/execution_plans/` to present as selectable options in the test runner menu.

### 2. `build.bat` — Nuitka Compilation Script

**Purpose**: Automates the entire build process.

**What it does**:
1. **Prerequisite checks** — Verifies Python is installed, installs Nuitka/ordered-set and
   Rich/Questionary if missing.
2. **Clean** — Removes previous `dist/` directory.
3. **Nuitka compilation** — Runs `python -m nuitka` with `--standalone` mode and all
   required flags:
   - `--standalone` — Bundles Python runtime and all dependencies into a self-contained folder
   - `--windows-console-mode=force` — Keeps the CMD window open (required for TUI)
   - `--include-package=src` — Compiles all `src/*.py` modules
   - `--include-package=rich,questionary,jinja2,openai,tiktoken,pandas,requests,mcp` — Bundles
     third-party dependencies
   - `--include-data-dir=templates=templates` / `prompts=prompts` / `engine=engine` — Bundles
     non-Python data directories (Jinja2 templates, JS runner files)
   - `--include-data-files=codegen_with_screenshots.js=...` / `tsconfig.json` / `package.json` —
     Bundles individual non-Python files required at runtime
   - `--include-module=run_pipeline,cleanup_raw_logs,...` — Includes root-level Python modules
     that are imported dynamically from the menu
   - `--output-filename=QEScriptsGenerator.exe` — Names the output executable
4. **Post-build assembly** — Copies `config/llm_config.json` as a template (user must add
   their own API keys), copies `runtime_config.json`, and places `install.bat` in the dist folder.

### 3. `dist_install.bat` — First-Run Setup Script for End Users

**Purpose**: Run once on the target machine to install non-Python prerequisites.

**What it does**:
1. Checks that Node.js is installed (required for Cucumber/Playwright runners)
2. Runs `npm install` to install Node dependencies from `package.json`
3. Runs `npx playwright install chromium firefox` to download browser binaries
4. Reminds the user to rename `llm_config.template.json` → `llm_config.json` and add API keys

---

## Modified Files

### Changes to Orchestrator Dispatch Functions

These are the **core changes** that make the exe work. The problem is explained in the
[next section](#the-module-dispatch-problem).

#### `src/e2e_orchestrator.py` — `_run()` function (line 35)

**What changed**: The `_run()` function previously executed all commands via `subprocess.run()`.
Now it detects commands matching `[sys.executable, "-m", "src.X", ...]` and dispatches them
directly via `importlib.import_module()` + `mod.main()`.

**Why**: Inside the Nuitka exe, `sys.executable` points to a non-existent `python.exe` in the
dist folder. Any `subprocess.run([sys.executable, "-m", ...])` call would fail with
`FileNotFoundError [WinError 2]`. The direct dispatch pattern bypasses this entirely.

**Non-Python commands** (e.g., `node codegen_with_screenshots.js`) still use the subprocess
fallback path unchanged.

**Additional fix**: Line 945 referenced `src.stepdefs_from_gherkin` (a non-existent module).
Corrected to `src.steps_from_gherkin` (the actual file name).

#### `src/e2e_workflow_orchestrator.py` — `run_step()` function (line 295)

**What changed**: Same pattern as `e2e_orchestrator.py._run()`. Detects Python module commands
and dispatches directly instead of spawning a subprocess.

**Why**: The Generate mode pipeline calls 15+ Python modules in sequence. All of these would
fail inside the exe without direct dispatch.

#### `run_pipeline.py` — `run_step()` function (line 67)

**What changed**: Previously built a subprocess command and ran it via `subprocess.run()`.
Now imports the appropriate orchestrator module (`src.e2e_orchestrator` or
`src.e2e_workflow_orchestrator`) directly and calls `main()` with patched `sys.argv`.

**Why**: `run_pipeline.py` is the entry point for the "Full Pipeline" menu option. It needs
the same direct dispatch for the same reason — `sys.executable` is not a real Python
interpreter inside the exe.

### `def main()` Wrappers Added to Modules

The direct dispatch pattern requires every dispatched module to have a callable `def main()`
function. Two modules only had `if __name__ == "__main__":` blocks without a wrapping function:

#### `src/reuse_index.py` — Added `def main()` (line 206)

Wraps the existing argparse + `build_reuse_index()` call in a `def main()` function.
The `if __name__ == "__main__":` block now simply calls `main()`.

#### `src/reuse_rewriter.py` — Added `def main()` (line 472)

Same pattern — wraps the existing argparse + rewriter invocation in `def main()`.

> **Note**: All other `src/*.py` modules already had `def main()` functions before these changes.

---

## The Module Dispatch Problem

### Why `subprocess.run([sys.executable, "-m", ...])` Fails in Nuitka

In normal Python:
```
sys.executable → "C:\Python313\python.exe"
subprocess.run([sys.executable, "-m", "src.generate_app_flow", ...])
→ Spawns: python.exe -m src.generate_app_flow ...
→ Works fine
```

In a Nuitka `--standalone` exe:
```
sys.executable → "C:\...\menu.dist\python.exe"  (DOES NOT EXIST)
subprocess.run([sys.executable, "-m", "src.generate_app_flow", ...])
→ FileNotFoundError: [WinError 2] The system cannot find the file specified
```

Nuitka compiles Python to C and bundles the Python runtime as DLLs, but does not create a
standalone `python.exe` in the dist folder. All Python code must run within the compiled exe.

### Why `runpy.run_module()` Fails in Nuitka

An alternative approach was `runpy.run_module("src.generate_app_flow")`, which executes a
module without spawning a subprocess. However, Nuitka's custom module loader
(`nuitka_module_loader`) does not implement the `get_code()` method that `runpy` requires:

```
AttributeError: 'nuitka_module_loader' object has no attribute 'get_code'
```

This is because Nuitka compiles modules to native code — there is no `.pyc` bytecode to return.

### The Solution: `importlib.import_module()` + `main()`

```python
mod = importlib.import_module("src.generate_app_flow")
main_fn = getattr(mod, "main")
main_fn()
```

This works because `importlib.import_module()` uses Nuitka's loader correctly (it only needs
`find_module()` / `load_module()`, not `get_code()`). The module is loaded as a compiled
extension, and calling `main()` executes it within the same process.

### Why `__file__` Resolution Works Without Changes

Nuitka `--standalone` mode preserves the `__file__` attribute of compiled modules. Inside
`dist/menu.dist/src/generate_app_flow.py`, `__file__` resolves to a path within the dist
folder. Since `Path(__file__).resolve().parent.parent` is the standard pattern used throughout
the codebase for finding the repo root, this works correctly without any modifications.

This means no changes were needed to path resolution in any of the `src/*.py` modules. The
`QE_EXE_DIR` environment variable is only set by `menu.py` for edge cases where modules
might need the exe's directory, but none of the core modules rely on it.

---

## How the Direct Dispatch Pattern Works

The dispatch happens at three levels, all using the same pattern:

### Level 1: `menu.py` → Module (for `-m` flag)

```
User runs: QEScriptsGenerator.exe -m src.generate_app_flow --project myapp
                                  ↓
menu.py._try_module_dispatch():
  sys.argv = ["QEScriptsGenerator.exe", "--project", "myapp"]  (rewritten)
  mod = importlib.import_module("src.generate_app_flow")
  mod.main()
```

### Level 2: `e2e_orchestrator.py._run()` → Module (for pipeline steps)

```
_run([sys.executable, "-m", "src.generate_app_flow", "--project", "myapp", ...])
  ↓
Detects: cmd[0]==sys.executable and cmd[1]=="-m"
  sys.argv = ["src.generate_app_flow", "--project", "myapp", ...]
  mod = importlib.import_module("src.generate_app_flow")
  mod.main()
```

### Level 3: `run_pipeline.py.run_step()` → Orchestrator Module

```
run_step(mode_name="Generate", project="myapp", ...)
  ↓
import src.e2e_workflow_orchestrator as _mod
sys.argv = ["run_pipeline", "--project", "myapp", ...]
_mod.main()
```

### Non-Python Commands (unchanged)

Commands like `["node", "codegen_with_screenshots.js", ...]` fall through to the regular
`subprocess.run()` path, which works fine since `node` is a real executable on PATH.

---

## Build Process

### Prerequisites

1. **Python 3.10+** with pip
2. **Visual Studio Build Tools** with "Desktop development with C++" workload (Nuitka needs
   a C compiler)
3. **Node.js** (LTS) for runtime test execution

### Steps

```batch
:: 1. Install Python dependencies
pip install -r requirements.txt
pip install nuitka ordered-set

:: 2. Run the build
build.bat

:: 3. Output location
:: dist\menu.dist\QEScriptsGenerator.exe
```

### What Gets Bundled

| Category | Items | Nuitka Flag |
|---|---|---|
| Python packages | `src/*`, `rich`, `questionary`, `jinja2`, `openai`, `tiktoken`, `pandas`, `requests`, `mcp` | `--include-package` |
| Root-level modules | `run_pipeline`, `cleanup_raw_logs`, `extract_gherkin`, `move_to_src`, `pipeline_safe_cleanup`, `llm_config_validate`, `validate_azure_config` | `--include-module` |
| Data directories | `templates/`, `prompts/`, `engine/` | `--include-data-dir` |
| Individual files | `codegen_with_screenshots.js`, `tsconfig.json`, `package.json` | `--include-data-files` |
| Config (post-build copy) | `config/llm_config.json` (as template), `config/runtime_config.json` | Post-build `copy` |

---

## Distribution & First-Run Setup

### What to Ship

The entire `dist/menu.dist/` folder. It contains:
- `QEScriptsGenerator.exe` — the main executable
- `*.dll` / `*.pyd` — compiled Python runtime and extensions
- `config/` — configuration templates
- `templates/`, `prompts/`, `engine/` — bundled data files
- `install.bat` — first-run setup script

### First-Run on Target Machine

1. Copy the `menu.dist/` folder to the target machine
2. Rename `config/llm_config.template.json` → `config/llm_config.json` and add API keys
3. Run `install.bat` (installs Node.js dependencies and Playwright browsers)
4. Double-click `QEScriptsGenerator.exe` to launch the menu

---

## Troubleshooting

### Common Issues

| Error | Cause | Fix |
|---|---|---|
| `FileNotFoundError: python.exe` | `subprocess.run([sys.executable, ...])` in an unpatched module | Ensure the module is dispatched through the direct import pattern, not via subprocess |
| `Module 'src.X' has no callable main()` | Module only has `if __name__` block, no `def main()` | Add `def main():` wrapper around the argparse/execution code |
| `nuitka_module_loader has no attribute 'get_code'` | Code uses `runpy.run_module()` | Replace with `importlib.import_module()` + `main()` call |
| `Cannot find module codegen_with_screenshots.js` | JS file not bundled in Nuitka dist | Add `--include-data-files=codegen_with_screenshots.js=codegen_with_screenshots.js` to `build.bat` |
| Window closes instantly on error | Unhandled exception in the pipeline | Check `qe_error.log` next to the exe for the full traceback |
| Azure 401 PermissionDenied | Wrong fields in `llm_config.json` | Use `api_key`/`base_url` for direct values; `api_key_env`/`base_url_env` are for env var *names* |

### Error Logging

All unhandled exceptions are written to `qe_error.log` next to the exe with timestamps.
This file persists even if the CMD window closes on crash.
