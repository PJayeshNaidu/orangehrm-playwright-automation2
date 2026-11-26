#!/usr/bin/env python3
"""
menu.py — QE Scripts Generator interactive CMD launcher

Dual purpose:
  1. When called as `exe -m <module> [args...]`:
     Dispatches to that module's main() function.
     This enables the existing subprocess-based orchestrators
     (e2e_orchestrator.py, run_pipeline.py) to call `sys.executable -m src.X`
     and have it route correctly inside the Nuitka-compiled binary.

  2. When called directly (no -m flag):
     Shows the interactive Rich/Questionary TUI menu.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# ── 0. Set EXE_DIR so modules can locate static assets (engine/, templates/) ──
EXE_DIR = str(Path(os.path.abspath(sys.argv[0])).parent)
os.environ.setdefault("QE_EXE_DIR", EXE_DIR)
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("PYTHONUTF8", "1")

# The env vars above only take effect for child processes. Force UTF-8 on THIS
# process's streams too, so in-process print() of ✓/✅ (e.g. modules invoked via
# _call_main) can't crash on a cp1252 Windows console.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# ── 0b. Reference the Playwright browser bundled inside the dist (offline) ─────
# When the dist ships a self-contained ms-playwright/ folder next to the exe,
# point Playwright at it so the recorder launches Firefox with no CDN download
# (client networks often block cdn.playwright.dev).  Set before module dispatch
# so every child process (node recorder, ts-node runner) inherits it.  Guarded by
# an existence check so source/dev runs keep using the default per-user cache.
_bundled_browsers = os.path.join(EXE_DIR, "ms-playwright")
if os.path.isdir(_bundled_browsers):
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = _bundled_browsers

# ── 1. Module dispatch (must run before any TUI imports) ─────────────────────
def _try_module_dispatch() -> None:
    """
    If invoked as `exe -m src.module arg1 arg2 ...`, import that module and
    call its main().  This lets the existing orchestrator subprocess chains
    (`subprocess.run([sys.executable, "-m", "src.X", ...])`) work transparently
    inside the compiled binary.
    """
    if len(sys.argv) >= 3 and sys.argv[1] == "-m":
        module_name = sys.argv[2]
        # Rewrite sys.argv so argparse inside the module sees only its own args
        sys.argv = [sys.argv[0]] + sys.argv[3:]

        import importlib
        try:
            mod = importlib.import_module(module_name)
        except ImportError as exc:
            print(f"[dispatch] Cannot import '{module_name}': {exc}", file=sys.stderr)
            sys.exit(1)

        main_fn = getattr(mod, "main", None)
        if not callable(main_fn):
            print(f"[dispatch] Module '{module_name}' has no callable main()", file=sys.stderr)
            sys.exit(1)
        main_fn()
        sys.exit(0)


_try_module_dispatch()

# ── 2. TUI imports (only reached when no -m dispatch) ────────────────────────
import subprocess

try:
    import questionary
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.rule import Rule
    from rich import print as rprint
except ImportError:
    print("Required packages missing. Run: pip install rich questionary")
    sys.exit(1)

console = Console()

# ── 3. Helpers ────────────────────────────────────────────────────────────────

def _banner() -> None:
    console.print()
    console.print(Panel.fit(
        "[bold cyan]MSS QE Scripts Generator[/bold cyan]\n"
        "[dim]AI-powered E2E test automation platform[/dim]",
        border_style="cyan",
        padding=(1, 4),
    ))
    console.print()


def _log_error(context: str, tb: str) -> None:
    """Write error to a log file next to the exe so it survives window close."""
    try:
        log_path = os.path.join(EXE_DIR, "qe_error.log")
        with open(log_path, "a", encoding="utf-8") as f:
            import datetime
            f.write(f"\n{'='*60}\n")
            f.write(f"{datetime.datetime.now().isoformat()}  [{context}]\n")
            f.write(tb)
            f.write("\n")
    except Exception:
        pass


def _call_main(fn, args: list[str]) -> None:
    """Call a module's main() by temporarily patching sys.argv."""
    import traceback
    old_argv = sys.argv[:]
    sys.argv = ["menu"] + args
    try:
        fn()
    except SystemExit as exc:
        if exc.code not in (0, None):
            console.print(f"[red]Command exited with code {exc.code}[/red]")
    except Exception as exc:
        tb = traceback.format_exc()
        _log_error(fn.__module__ + "." + fn.__qualname__, tb)
        console.print(f"\n[red bold]ERROR:[/red bold] {exc}")
        console.print("[dim]" + tb + "[/dim]")
    finally:
        sys.argv = old_argv


def _resolve_cmd(name: str) -> str:
    """
    Resolve a command to its full path on Windows.
    On Windows, tools like npx/streamlit are installed as .cmd files which
    subprocess.Popen cannot find without shell=True or an explicit path.
    shutil.which() handles PATHEXT and resolves .cmd/.exe correctly.
    """
    import shutil
    resolved = shutil.which(name)
    if resolved:
        return resolved
    # Fallback: return as-is (will fail clearly if not found)
    return name


def _stream_subprocess(cmd: list[str], cwd: str | None = None, extra_env: dict | None = None) -> int:
    """Run a subprocess and stream its output live to the console."""
    # Resolve the executable (first element) so Windows .cmd files are found
    cmd = [_resolve_cmd(cmd[0])] + cmd[1:]
    env = os.environ.copy()
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env.setdefault("PYTHONUTF8", "1")
    if extra_env:
        env.update(extra_env)
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        cwd=cwd or EXE_DIR,
    )
    for line in proc.stdout:
        console.print(line, end="")
    proc.wait()
    return proc.returncode


def _ask_text(prompt: str, default: str = "") -> str:
    val = questionary.text(prompt, default=default).ask()
    return (val or "").strip()


def _ask_select(prompt: str, choices: list[str]) -> str:
    return questionary.select(prompt, choices=choices).ask() or ""


def _ask_confirm(prompt: str, default: bool = False) -> bool:
    return questionary.confirm(prompt, default=default).ask()


def _ask_checkbox(prompt: str, choices: list[str], default_checked: list[str] | None = None) -> list[str]:
    """Multi-select prompt. Returns the list of checked values (possibly empty)."""
    checked = set(default_checked or [])
    opts = [questionary.Choice(c, checked=c in checked) for c in choices]
    result = questionary.checkbox(prompt, choices=opts).ask()
    return result or []


def _pause() -> None:
    questionary.press_any_key_to_continue("Press any key to return to menu...").ask()


def _discover_scenarios(project: str) -> list[str]:
    """
    Return a sorted list of scenario names found in <project>/functional/scenarios/.
    Filenames follow the pattern: scenario_<scenario>.txt
    """
    project_dir = os.path.join(EXE_DIR, project)
    if not os.path.isdir(project_dir):
        project_dir = project
    if not os.path.isdir(project_dir):
        return []

    scenarios_dir = os.path.join(project_dir, "functional", "scenarios")
    if not os.path.isdir(scenarios_dir):
        return []

    return sorted(
        f[len("scenario_"):-len(".txt")]
        for f in os.listdir(scenarios_dir)
        if f.startswith("scenario_") and f.endswith(".txt")
    )


def _ask_scenario(project: str, prompt: str = "Scenario suffix:") -> str:
    """
    Ask the user for a scenario name.

    If existing scenarios are discovered under the project directory they are
    presented as a selectable list (plus an '[Enter new scenario name]' option).
    If no scenarios exist yet the user is asked to type the name directly.
    """
    scenarios = _discover_scenarios(project) if project else []
    if scenarios:
        choices = scenarios + ["[Enter new scenario name]"]
        choice = _ask_select(f"{prompt} (select existing or enter new)", choices)
        if choice is None or choice == "[Enter new scenario name]":
            return _ask_text("New scenario name:")
        return choice
    return _ask_text(prompt)


# ── 4. Menu Actions ───────────────────────────────────────────────────────────

def action_new_project() -> None:
    console.print(Rule("[bold]New Project Setup[/bold]"))
    project = _ask_text("Project name (e.g. banking_app):")
    if not project:
        return
    from src import platform_setup
    console.print(f"\n[cyan]Setting up project:[/cyan] {project}\n")
    _call_main(platform_setup.main, ["--project", project])
    _pause()


def action_create_scenario_notes() -> None:
    console.print(Rule("[bold]Create Scenario Notes[/bold]"))
    project = _ask_text("Project name (e.g. banking_app):")
    if not project:
        return

    suffix = _ask_text("Scenario suffix (e.g. login, TransferFunds):")
    if not suffix:
        return

    # Warn if file already exists
    import pathlib
    existing = pathlib.Path(project) / "functional" / "scenarios" / f"scenario_{suffix}.txt"
    if existing.exists():
        console.print(f"[yellow]Note:[/yellow] A notes file already exists at: {existing}")
        if not _ask_confirm("Overwrite it?", default=False):
            return

    console.print(
        "\n[dim]Enter the scenario notes below. Describe what the user does in this scenario "
        "(e.g. 'User logs in with valid credentials and lands on the dashboard').\n"
        "When finished, press [bold]Enter[/bold] then [bold]Alt+Enter[/bold] (or type a blank line "
        "and press Enter twice to finish).[/dim]\n"
    )

    # Use questionary textarea for multi-line input
    notes = questionary.text(
        "Scenario notes:",
        multiline=True,
        instruction="(Alt+Enter or Esc+Enter to submit)",
    ).ask()

    if not notes or not notes.strip():
        console.print("[red]Notes cannot be empty. Cancelled.[/red]")
        _pause()
        return

    import create_scenario_notes as _csn
    out_path = _csn.create_scenario_notes(project, suffix, notes)
    console.print(f"\n[green]✅ Scenario notes written to:[/green] {out_path}")
    _pause()


def action_learn() -> None:
    console.print(Rule("[bold]Learn — Record User Interactions[/bold]"))
    project = _ask_text("Project name:")
    scenario = _ask_scenario(project)
    if not project or not scenario:
        return

    args = ["--mode", "Learn", "--project", project, "--scenario-suffix", scenario]

    url = _ask_text("Target URL (e.g. http://localhost:3000):")
    if url:
        args += ["--url", url]
    if _ask_confirm("Run OCR on screenshots? (--run-ocr)", default=False):
        args.append("--run-ocr")

    from src.e2e_orchestrator import main as orch_main
    console.print(f"\n[cyan]Running Learn mode for:[/cyan] {project} / {scenario}\n")
    _call_main(orch_main, args)
    _pause()


def action_full_pipeline() -> None:
    console.print(Rule("[bold]Run Full Pipeline (Inspect → Generate)[/bold]"))
    project = _ask_text("Project name:")
    scenario = _ask_scenario(project, "Scenario suffix (e.g. TransferFunds):")
    if not project or not scenario:
        return

    llm = _ask_select("LLM provider:", ["openrouter", "azure", "openai"])
    mcp_url = _ask_text("MCP server URL (leave blank to skip):", default="")
    use_ts = _ask_confirm("Generate TypeScript files? (--ts)", default=True)
    inline_data = _ask_confirm("Use inline test data? (--inline-testdata)", default=False)

    start = _ask_select("Start step:", ["1 - Inspect", "2 - Model", "3 - Assert", "4 - Generate"])
    end = _ask_select("End step:", ["4 - Generate", "3 - Assert", "2 - Model", "1 - Inspect"])
    start_idx = int(start[0])
    end_idx = int(end[0])

    args = [
        "--project", project,
        "--scenario", scenario,
        "--llm", llm,
        "--start", str(start_idx),
        "--end", str(end_idx),
    ]
    if mcp_url:
        args += ["--mcp-url", mcp_url]
    if use_ts:
        args.append("--ts")
    if inline_data:
        args.append("--inline-testdata")

    import run_pipeline
    console.print(f"\n[cyan]Running pipeline for:[/cyan] {project} / {scenario}\n")
    _call_main(run_pipeline.main, args)
    _pause()


def action_individual_mode() -> None:
    console.print(Rule("[bold]Run Individual Mode[/bold]"))
    mode = _ask_select("Select mode:", [
        "Inspect — Generate functional docs",
        "Model   — Build navigation model",
        "Assert  — Generate TS/TC",
        "Generate — Create runnable automation",
        "Evolve  — Merge global knowledge",
    ])
    mode_name = mode.split()[0]

    project = _ask_text("Project name:")
    scenario = _ask_scenario(project)
    if not project or not scenario:
        return

    args = ["--mode", mode_name, "--project", project, "--scenario-suffix", scenario]

    if mode_name in ("Inspect", "Model", "Assert", "Generate"):
        llm = _ask_select("LLM provider:", ["openrouter", "azure", "openai"])
        args += ["--llm", llm]
        if mode_name == "Assert":
            mcp_url = _ask_text("MCP server URL (leave blank to skip):", default="")
            if mcp_url:
                args += ["--mcp-url", mcp_url]
        if mode_name == "Generate":
            if _ask_confirm("Generate TypeScript? (--ts)", default=True):
                args.append("--ts")

    elif mode_name == "Evolve":
        if _ask_confirm("Force locator refresh? (--force-locators)", default=False):
            args.append("--force-locators")

    from src.e2e_orchestrator import main as orch_main
    console.print(f"\n[cyan]Running {mode_name} mode for:[/cyan] {project} / {scenario}\n")
    _call_main(orch_main, args)
    _pause()


def action_utilities() -> None:
    console.print(Rule("[bold]Utilities[/bold]"))
    choice = _ask_select("Select utility:", [
        "Clean Raw Logs      — Filter/deduplicate raw JSON logs",
        "Pipeline Safe Clean — Preserve pipeline-needed data while cleaning",
        "Extract Gherkin     — Extract step patterns from TypeScript files",
        "Move to Src         — Copy generated artefacts into project/src/",
        "Back",
    ])

    if choice.startswith("Back"):
        return

    elif choice.startswith("Clean Raw Logs"):
        input_file = _ask_text("Path to raw log JSON file:")
        if not input_file:
            return
        output_file = _ask_text("Output file path (blank = overwrite input):", default="")
        dry_run = _ask_confirm("Dry run? (no files modified)", default=False)
        aggressive = _ask_confirm("Aggressive mode? (remove all network/lifecycle events)", default=False)
        args = [input_file]
        if output_file:
            args += ["--output", output_file]
        if dry_run:
            args.append("--dry-run")
        if aggressive:
            args.append("--aggressive")
        import cleanup_raw_logs
        _call_main(cleanup_raw_logs.main, args)

    elif choice.startswith("Pipeline Safe Clean"):
        input_file = _ask_text("Path to raw log JSON file:")
        if not input_file:
            return
        output_file = _ask_text("Output file path (blank = auto-name):", default="")
        dry_run = _ask_confirm("Dry run?", default=False)
        args = [input_file]
        if output_file:
            args += ["--output", output_file]
        if dry_run:
            args.append("--dry-run")
        import pipeline_safe_cleanup
        _call_main(pipeline_safe_cleanup.main, args)

    elif choice.startswith("Extract Gherkin"):
        folder = _ask_text("Folder to scan for .ts step files:")
        if not folder:
            return
        output = _ask_text("Output JSON file:", default="gherkin_steps_grouped.json")
        import extract_gherkin
        _call_main(extract_gherkin.main, [folder, "-o", output])

    elif choice.startswith("Move to Src"):
        project = _ask_text("Project name:")
        scenario = _ask_scenario(project, "Scenario name:")
        if not project or not scenario:
            return
        dry_run = _ask_confirm("Dry run? (no files copied)", default=False)
        args = ["--scenario", scenario, "--project", project]
        if dry_run:
            args.append("--dry-run")
        import move_to_src
        _call_main(move_to_src.main, args)

    _pause()


def _discover_execution_plans(project_dir: str) -> list[str]:
    """Return list of execution plan JSON filenames found in <project>/execution_plans/."""
    plans_dir = os.path.join(project_dir, "execution_plans")
    if not os.path.isdir(plans_dir):
        return []
    return sorted(f for f in os.listdir(plans_dir) if f.endswith(".json"))


def action_run_tests() -> None:
    console.print(Rule("[bold]Run Tests[/bold]"))

    test_type = _ask_select("Select test runner:", [
        "Cucumber-JS  (via execution plan)",
        "Playwright   (via execution plan)",
        "Back",
    ])
    if test_type == "Back":
        return

    project = _ask_text("Project name:")
    if not project:
        return

    # Resolve project directory
    project_dir = os.path.join(EXE_DIR, project)
    if not os.path.isdir(project_dir):
        project_dir = project

    # Discover and select execution plan
    plans = _discover_execution_plans(project_dir)
    if plans:
        plan_choice = _ask_select(
            "Select execution plan:",
            plans + ["[enter path manually]"],
        )
        if plan_choice == "[enter path manually]":
            plan_filename = _ask_text("Execution plan path (relative to project or absolute):")
        else:
            plan_filename = plan_choice
        # Build absolute path
        if os.path.isabs(plan_filename):
            plan_path = plan_filename
        else:
            plan_path = os.path.join(project_dir, "execution_plans", plan_filename)
            if not os.path.exists(plan_path):
                plan_path = os.path.join(project_dir, plan_filename)
    else:
        plan_filename = _ask_text(
            "No execution plans found. Enter path to execution plan JSON:",
        )
        plan_path = plan_filename if os.path.isabs(plan_filename) else os.path.join(project_dir, plan_filename)

    if not os.path.exists(plan_path):
        console.print(f"[red]Execution plan not found:[/red] {plan_path}")
        _pause()
        return

    # Paths to engine runners (relative to EXE_DIR)
    cucumber_runner = os.path.join(EXE_DIR, "engine", "runner", "cucumber_runner_from_plan.js")
    playwright_runner = os.path.join(EXE_DIR, "engine", "runner", "playwright_runner_from_plan.ts")

    extra_env = {"PROJECT_ROOT": project_dir}

    if "Cucumber" in test_type:
        # Step 1: build composite feature via gherkin_chain_builder
        console.print(f"\n[cyan]Step 1/2 — Building composite feature from execution plan...[/cyan]\n")
        from src.gherkin_chain_builder import main as chain_builder_main
        _call_main(chain_builder_main, [
            "--project", project_dir,
            "--execution_plan", plan_path,
        ])

        # Step 2: run via cucumber_runner_from_plan.js
        console.print(f"\n[cyan]Step 2/2 — Running Cucumber via execution plan runner...[/cyan]\n")
        if not os.path.exists(cucumber_runner):
            console.print(f"[red]Runner not found:[/red] {cucumber_runner}")
            _pause()
            return
        cmd = ["node", cucumber_runner, plan_path]
        rc = _stream_subprocess(cmd, cwd=EXE_DIR, extra_env=extra_env)

    else:
        # Playwright runner via ts-node
        console.print(f"\n[cyan]Running Playwright via execution plan runner...[/cyan]\n")
        if not os.path.exists(playwright_runner):
            console.print(f"[red]Runner not found:[/red] {playwright_runner}")
            _pause()
            return
        cmd = ["npx", "ts-node", playwright_runner, plan_path]
        rc = _stream_subprocess(cmd, cwd=EXE_DIR, extra_env=extra_env)

    if rc != 0:
        console.print(f"\n[red]Tests exited with code {rc}[/red]")
    _pause()


def action_generate_API_features() -> None:
    console.print(Rule("[bold]Generate API Features from OpenAPI Spec[/bold]"))
    spec_path = _ask_text("Path to OpenAPI JSON spec file:")
    if not spec_path:
        return

    config_path = _ask_text("Path to config JSON sidecar (leave blank for pure inference):", default="")
    mode = _ask_select("Output mode:", [
        "drafts             — write under bdd_suite/drafts (safe default)",
        "atomic-skip        — write into live dirs, skip existing files",
        "atomic-overwrite   — write into live dirs, overwrite existing files",
    ])
    mode_val = mode.split()[0]

    out_dir = ""
    if mode_val == "drafts":
        out_dir = _ask_text("Output root (leave blank for default bdd_suite/drafts):", default="")

    args = ["--spec", spec_path, "--mode", mode_val]
    if config_path:
        args += ["--config", config_path]
    if out_dir:
        args += ["--out", out_dir]

    import generate_API_features
    console.print(f"\n[cyan]Generating atomic features from:[/cyan] {spec_path}\n")
    _call_main(generate_API_features.main, args)
    _pause()


def action_create_execution_plan_config() -> None:
    console.print(Rule("[bold]Create Execution Plan Config[/bold]"))
    project = _ask_text("Project name:")
    if not project:
        return
    config_name = _ask_text("Config file name (e.g. login_transfer):")
    if not config_name:
        return

    # Resolve project dir (EXE_DIR-aware), matching action_run_tests.
    project_dir = os.path.join(EXE_DIR, project)
    if not os.path.isdir(project_dir):
        project_dir = project

    import create_execution_plan_config as cepc

    features = cepc.discover_feature_files(project_dir)
    if not features:
        console.print(
            f"[red]No .feature files found under[/red] "
            f"{os.path.join(project_dir, 'features')} [red](or src/features).[/red]"
        )
        _pause()
        return

    feature_by_name = {f.name: f for f in features}

    # ── Scenario chaining loop ────────────────────────────────────────────────
    DONE = "✅ Done — finish chaining"
    BACK = "[Back — pick another feature]"
    scenario_chain: list[str] = []

    while True:
        feature_choices = list(feature_by_name.keys())
        if scenario_chain:
            feature_choices.append(DONE)  # end-of-list finish option
        prompt = "Select a feature file to pick a scenario from"
        prompt += " (or finish):" if scenario_chain else ":"
        feature_choice = _ask_select(prompt, feature_choices)
        if not feature_choice or feature_choice == DONE:
            break

        scenarios = cepc.parse_scenarios(feature_by_name[feature_choice])
        if not scenarios:
            console.print(f"[yellow]No tagged scenarios found in {feature_choice}.[/yellow]")
            continue

        display_to_name: dict[str, str] = {}
        scen_choices: list[str] = []
        for sc in scenarios:
            marker = "  (added)" if sc["name"] in scenario_chain else ""
            display = f"{sc['name']} — {sc['title']}{marker}"
            scen_choices.append(display)
            display_to_name[display] = sc["name"]
        scen_choices.append(BACK)

        scen_choice = _ask_select("Select a scenario to add to the chain:", scen_choices)
        if not scen_choice or scen_choice == BACK:
            continue

        name = display_to_name[scen_choice]
        scenario_chain.append(name)
        console.print(
            f"[green]Added:[/green] {name}   [dim]chain: {' → '.join(scenario_chain)}[/dim]"
        )

    if not scenario_chain:
        console.print("[yellow]No scenarios selected. Cancelled.[/yellow]")
        _pause()
        return

    # ── Remaining parameters (baseUrl free-text; the rest are menus) ──────────
    plan_name = _ask_text("plan_name:", default=cepc._normalize_config_name(config_name))
    base_url = _ask_text("baseUrl (e.g. http://localhost:3000, blank to omit):", default="")
    browser = _ask_select("browser:", cepc.BROWSERS)
    data_strategy = _ask_select("test_data_strategy:", cepc.DATA_STRATEGIES)
    driver_scenario = _ask_select("driver_scenario (drives data iteration):", scenario_chain)
    if not browser or not data_strategy or not driver_scenario:
        console.print("[yellow]Cancelled.[/yellow]")
        _pause()
        return
    new_browser = _ask_checkbox(
        "new_browser_scenarios (force a fresh browser — space to toggle):",
        scenario_chain,
        default_checked=[scenario_chain[0]],
    )
    auto_role = _ask_confirm("auto_role_detection?", default=True)
    script_choice = _ask_select("script_type:", ["(leave unset)"] + cepc.SCRIPT_TYPES)
    script_type = None if script_choice in ("", "(leave unset)") else script_choice

    config = cepc.build_config(
        plan_name=plan_name or cepc._normalize_config_name(config_name),
        base_url=base_url,
        browser=browser,
        test_data_strategy=data_strategy,
        driver_scenario=driver_scenario,
        scenario_chain=scenario_chain,
        new_browser_scenarios=new_browser,
        auto_role_detection=auto_role,
        script_type=script_type,
    )
    out_path = cepc.write_config(project_dir, config_name, config)
    console.print(f"\n[green]✅ Config written to:[/green] {out_path}")

    # Offer to run the generator right away (create config → generate plan).
    if _ask_confirm("Generate the execution plan from this config now?", default=False):
        config_file = f"config_{cepc._normalize_config_name(config_name)}.json"
        from src.execution_plan_generator import main as ep_main
        console.print(f"\n[cyan]Generating execution plan from:[/cyan] {config_file}\n")
        _call_main(ep_main, ["--project", project_dir, "--config", config_file])

    _pause()


def action_generate_execution_plans() -> None:
    console.print(Rule("[bold]Generate Execution Plans[/bold]"))
    choice = _ask_select("Select action:", [
        "Create Config File      — Chain scenarios into a config",
        "Generate Execution Plan — Build the plan from an existing config",
        "Back",
    ])
    if not choice or choice.startswith("Back"):
        return

    if choice.startswith("Create Config File"):
        action_create_execution_plan_config()
        return

    # Generate Execution Plan from an existing config
    project = _ask_text("Project name:")
    config_name = _ask_text("Config file name (e.g. login_nav_logout):")
    if not project or not config_name:
        return
    config_file = f"config_{config_name}.json"
    from src.execution_plan_generator import main as ep_main
    console.print(f"\n[cyan]Generating execution plan from:[/cyan] {config_file}\n")
    _call_main(ep_main, ["--project", project, "--config", config_file])
    _pause()


def action_configuration() -> None:
    console.print(Rule("[bold]Configuration[/bold]"))
    choice = _ask_select("Select action:", [
        "Validate LLM Config",
        "Validate Azure Config",
        "Back",
    ])

    if choice == "Back":
        return

    elif choice == "Validate LLM Config":
        config_path = _ask_text("Config path:", default="config/llm_config.json")
        provider = _ask_text("Provider override (blank = use default):", default="")
        args = ["--config", config_path]
        if provider:
            args += ["--provider", provider]
        import llm_config_validate
        _call_main(llm_config_validate.main, args)

    elif choice == "Validate Azure Config":
        import validate_azure_config
        validate_azure_config.main()

    _pause()


# ── 5. Main menu loop ─────────────────────────────────────────────────────────

MENU_CHOICES = [
    "1  New Project Setup",
    "2  Create Scenario Notes",
    "3  Learn Mode  (Record user interactions)",
    "4  Run Full Pipeline  (Inspect → Generate)",
    "5  Run Individual Mode",
    "6  Generate Execution Plans  (Create config / Build plan)",
    "7  Utilities",
    "8  Run Tests  (Cucumber / Playwright)",
    "9  Generate API Feature File  (from OpenAPI spec)",
    "10  Configuration & Validation",
    "11  Exit",
]

ACTION_MAP = {
    "1": action_new_project,
    "2": action_create_scenario_notes,
    "3": action_learn,
    "4": action_full_pipeline,
    "5": action_individual_mode,
    "6": action_generate_execution_plans,
    "7": action_utilities,
    "8": action_run_tests,
    "9": action_generate_API_features,
    "10": action_configuration,
    "11": None,
}


def main() -> None:
    _banner()
    while True:
        choice = questionary.select(
            "What would you like to do?",
            choices=MENU_CHOICES,
        ).ask()

        if choice is None:
            break

        key = choice.split()[0]
        fn = ACTION_MAP.get(key)

        if fn is None:  # Exit
            console.print("\n[cyan]Goodbye![/cyan]\n")
            break

        console.print()
        try:
            fn()
        except KeyboardInterrupt:
            console.print("\n[yellow]Interrupted — returning to menu.[/yellow]")
        except Exception as exc:
            import traceback
            tb = traceback.format_exc()
            _log_error("main_loop", tb)
            console.print(f"\n[red bold]Unhandled error:[/red bold] {exc}")
            console.print("[dim]" + tb + "[/dim]")
            _pause()
        console.print()


if __name__ == "__main__":
    main()
