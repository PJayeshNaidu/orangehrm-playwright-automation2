"""
E2E Orchestrator (Learn, Inspect, Model, Assert, Generate, Evolve)

Usage:
  Learn:    python -m src.e2e_orchestrator --mode Learn    --project banking_app --scenario-suffix s001 --url http://localhost:3000 [--run-ocr]
  Inspect:  python -m src.e2e_orchestrator --mode Inspect  --project banking_app --scenario-suffix s001 --llm openrouter [--llm-config config/llm_config.json]
  Model:    python -m src.e2e_orchestrator --mode Model    --project banking_app --scenario-suffix s001 --llm openrouter [--llm-config config/llm_config.json]
  Assert:   python -m src.e2e_orchestrator --mode Assert   --project banking_app --scenario-suffix s001 --llm openrouter [--llm-config config/llm_config.json] [--mcp-url http://localhost:8000]
  Generate: python -m src.e2e_orchestrator --mode Generate --project banking_app --scenario-suffix s001 --llm openrouter [--llm-config config/llm_config.json] [--ts]
  Evolve:   python -m src.e2e_orchestrator --mode Evolve   --project banking_app --scenario-suffix s001 [--force-locators]

Notes:
- Learn:   runs the manual recorder to capture app_json_suffix_json and screenshots under raw_logs
- Inspect: generates functional/analysis documents from scenario
- Model:   builds modeling artifacts from raw logs and flow, extracts reusable components
- Assert:  produces TS/TC and enriched locators; promotes synthetic messages and merges them idempotently
- Generate: emits Gherkin, Stepdefs, POMs, and Playwright specs
- Evolve:  any post-generation refactors; optional
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import List, Optional

from src.project_config import resolve_project


REPO_ROOT = Path(os.getcwd())


def _run(cmd: List[str], cwd: Optional[Path] = None) -> None:
    """
    Run a command.  When the command is `[sys.executable, "-m", "src.X", ...]`
    (the common pattern in this file), dispatch directly to the module's main()
    instead of spawning a subprocess.  This is required inside a Nuitka-compiled
    exe where sys.executable is a stub that cannot run `python -m`.
    """
    import importlib
    import traceback as _tb

    # Detect: exe -m src.module [args...]
    if (
        len(cmd) >= 3
        and cmd[0] == sys.executable
        and cmd[1] == "-m"
    ):
        module_name = cmd[2]
        module_args = cmd[3:]
        print(" -> [direct]", module_name, *module_args)
        old_argv = sys.argv[:]
        sys.argv = [module_name] + module_args
        try:
            mod = importlib.import_module(module_name)
            main_fn = getattr(mod, "main", None)
            if not callable(main_fn):
                raise RuntimeError(f"Module '{module_name}' has no callable main() function")
            main_fn()
        except SystemExit as exc:
            code = exc.code if exc.code is not None else 0
            if code not in (0, None):
                raise SystemExit(code)
        except Exception as exc:
            print(f"[ERROR] {module_name}: {exc}", file=sys.stderr)
            _tb.print_exc()
            raise SystemExit(1)
        finally:
            sys.argv = old_argv
        return

    # Fallback: real subprocess (node, npx, etc.)
    print(" ->", " ".join(cmd))
    env = os.environ.copy()
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env.setdefault("PYTHONUTF8", "1")
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None, env=env)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


# Pipeline step definitions for enhanced reporting
PIPELINE_STEPS_INFO = {
    "generate_ts_tc_enriched": {
        "description": "Enriches TS/TC with locator mappings and validates controls",
        "inputs": ["tstc_initial.md", "slim_locator.json"],
        "outputs": ["tstc_enriched.md"]
    },
    "workflow_from_tstc": {
        "description": "Generates workflow.json from enriched TS/TC",
        "inputs": ["tstc_enriched.md", "slim_locator.json"],
        "outputs": ["workflow.json"]
    },
    "gherkin_from_tstc": {
        "description": "Generates Gherkin feature files from TS/TC",
        "inputs": ["tstc_enriched.md", "slim_locator.json"],
        "outputs": [".feature"]
    },
    "pw_spec_from_gherkin": {
        "description": "Generates Playwright spec files from Gherkin",
        "inputs": [".feature", "slim_locator.json"],
        "outputs": [".spec.ts"]
    },
    "steps_from_gherkin": {
        "description": "Generates step definitions from Gherkin features",
        "inputs": [".feature", "workflow.json"],
        "outputs": ["steps.ts"]
    },
    "pom_from_workflow": {
        "description": "Generates Page Object Models from workflow",
        "inputs": ["workflow.json", "slim_locator.json"],
        "outputs": ["pages/", "workflows/"]
    },
    "specs_from_pom": {
        "description": "Generates Playwright specs from POM",
        "inputs": ["workflow.json"],
        "outputs": [".spec.ts"]
    }
}


def _generate_unresolved_report(workflow_path: Path, report_path: Path, project_path: Path = None, suffix: str = "") -> int:
    """
    Scan a workflow.json file for UNRESOLVED nodes and generate an enhanced report.
    
    Enhanced report includes:
    - Step index and position within scenario
    - Full step details (action, control, data, page)
    - Previous and next step context
    - Pipeline source information with inputs/outputs
    - Reason for unresolved status
    
    The workflow structure from workflow_from_tstc is:
    {
      "feature": "...",
      "scenarios": [
        {
          "name": "...",
          "steps": [
            { "type": "UNRESOLVED", "original_step": "...", "reason": "...", "unresolved_source": {...}, ... }
          ]
        }
      ]
    }
    
    Returns:
        int: Count of unresolved steps found
    """
    import json
    
    unresolved_steps = []
    total_steps = 0
    scenarios_affected = set()
    
    if not workflow_path.exists():
        print(f"Workflow file not found: {workflow_path}")
        return 0
    
    try:
        with open(workflow_path, "r", encoding="utf-8") as f:
            workflow = json.load(f)
        
        # Determine project-relative paths for reporting
        project_root = project_path or workflow_path.parent.parent
        
        # Traverse workflow scenarios and steps
        scenarios = workflow.get("scenarios", [])
        for scenario_idx, scenario in enumerate(scenarios):
            if not isinstance(scenario, dict):
                continue
            scenario_name = scenario.get("name", "Unknown")
            steps = scenario.get("steps", [])
            num_steps = len(steps)
            
            for step_idx, step in enumerate(steps):
                if not isinstance(step, dict):
                    continue
                total_steps += 1
                
                if step.get("type") == "UNRESOLVED":
                    scenarios_affected.add(scenario_name)
                    
                    # Get previous step context
                    prev_step = None
                    if step_idx > 0:
                        ps = steps[step_idx - 1]
                        prev_step = {
                            "page": ps.get("page", ""),
                            "action": ps.get("action", ""),
                            "control": ps.get("control", ""),
                            "data": ps.get("data")
                        }
                    
                    # Get next step context
                    next_step = None
                    if step_idx < num_steps - 1:
                        ns = steps[step_idx + 1]
                        next_step = {
                            "page": ns.get("page", ""),
                            "action": ns.get("action", ""),
                            "control": ns.get("control", ""),
                            "data": ns.get("data")
                        }
                    
                    # Build pipeline source info
                    unresolved_source = step.get("unresolved_source", {})
                    pipeline_step_name = unresolved_source.get("pipeline_step", "unknown")
                    step_info = PIPELINE_STEPS_INFO.get(pipeline_step_name, {})
                    
                    # Build actual file paths based on suffix
                    inputs_with_paths = {}
                    outputs_with_paths = {}
                    if suffix and project_root:
                        for inp in step_info.get("inputs", []):
                            if "tstc_initial" in inp:
                                inputs_with_paths["tstc_initial"] = f"tstc/tstc_initial_{suffix}.md"
                            elif "tstc_enriched" in inp:
                                inputs_with_paths["tstc_enriched"] = f"tstc/tstc_enriched_{suffix}.md"
                            elif "slim_locator" in inp:
                                inputs_with_paths["slim_locator"] = f"locators/slim_locator_{suffix}.json"
                            elif "workflow" in inp:
                                inputs_with_paths["workflow"] = f"workflows/{suffix}.workflow.json"
                            elif ".feature" in inp:
                                inputs_with_paths["feature"] = f"features/tstc_enriched_{suffix}.feature"
                        
                        for out in step_info.get("outputs", []):
                            if "tstc_enriched" in out:
                                outputs_with_paths["tstc_enriched"] = f"tstc/tstc_enriched_{suffix}.md"
                            elif "workflow" in out:
                                outputs_with_paths["workflow"] = f"workflows/{suffix}.workflow.json"
                            elif ".feature" in out:
                                outputs_with_paths["feature"] = f"features/tstc_enriched_{suffix}.feature"
                            elif ".spec.ts" in out:
                                outputs_with_paths["spec"] = f"specs/{suffix.lower()}.spec.ts"
                            elif "steps" in out:
                                outputs_with_paths["steps"] = f"steps/{suffix}_steps.ts"
                            elif "pages/" in out:
                                outputs_with_paths["pages"] = "pom/pages/"
                            elif "workflows/" in out:
                                outputs_with_paths["workflows"] = "pom/workflows/"
                    
                    pipeline_source_info = {
                        "step_name": pipeline_step_name,
                        "detection_type": unresolved_source.get("detection_type", "unknown"),
                        "description": unresolved_source.get("description", step_info.get("description", "")),
                        "inputs": inputs_with_paths or step_info.get("inputs", []),
                        "outputs": outputs_with_paths or step_info.get("outputs", [])
                    }
                    
                    unresolved_entry = {
                        "scenario": scenario_name,
                        "scenario_index": scenario_idx,
                        "step_index": step_idx,
                        "step_position": f"Step {step_idx + 1} of {num_steps}",
                        
                        "step_details": {
                            "original_step_text": step.get("original_step", ""),
                            "page": step.get("page", ""),
                            "action": step.get("action", ""),
                            "control": step.get("control", ""),
                            "data": step.get("data"),
                            "keyword": step.get("explicit_keyword", "When")
                        },
                        
                        "reason": step.get("reason", "Unknown reason"),
                        
                        "pipeline_source": pipeline_source_info,
                        
                        "context": {
                            "previous_step": prev_step,
                            "next_step": next_step
                        }
                    }
                    
                    unresolved_steps.append(unresolved_entry)
        
        # Generate enhanced report
        report = {
            "summary": {
                "total_steps": total_steps,
                "unresolved_count": len(unresolved_steps),
                "unresolved_percentage": (len(unresolved_steps) / total_steps * 100) if total_steps > 0 else 0,
                "scenarios_affected": len(scenarios_affected),
                "scenarios_affected_names": list(scenarios_affected)
            },
            "unresolved_steps": unresolved_steps,
            "by_pipeline_step": {},
            "by_reason_type": {}
        }
        
        # Aggregate by pipeline step
        for entry in unresolved_steps:
            ps_name = entry["pipeline_source"]["step_name"]
            if ps_name not in report["by_pipeline_step"]:
                report["by_pipeline_step"][ps_name] = []
            report["by_pipeline_step"][ps_name].append({
                "scenario": entry["scenario"],
                "step_position": entry["step_position"],
                "original_step": entry["step_details"]["original_step_text"]
            })
        
        # Aggregate by detection type
        for entry in unresolved_steps:
            det_type = entry["pipeline_source"]["detection_type"]
            if det_type not in report["by_reason_type"]:
                report["by_reason_type"][det_type] = 0
            report["by_reason_type"][det_type] += 1
        
        report_path.parent.mkdir(parents=True, exist_ok=True)
        with open(report_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
        
        print(f"Unresolved report: {report_path}")
        if unresolved_steps:
            print(f"   Total steps: {total_steps}, Unresolved: {len(unresolved_steps)} ({report['summary']['unresolved_percentage']:.1f}%)")
            print(f"   Scenarios affected: {len(scenarios_affected)}")
            if report["by_pipeline_step"]:
                print(f"   By pipeline step:")
                for ps, items in report["by_pipeline_step"].items():
                    print(f"     - {ps}: {len(items)} unresolved")
        else:
            print(f"   All {total_steps} steps resolved successfully")
        
        return len(unresolved_steps)
        
    except Exception as e:
        print(f"Error generating unresolved report: {e}")
        import traceback
        traceback.print_exc()
        return 0


def run_learn(
    project: Path,
    suffix: str,
    url: str | None,
    run_ocr: bool = False,
    ocr_overwrite: bool = False,
) -> None:
    """
    Learn Phase: Run the manual recorder to capture app interactions and screenshots.
    
    LEARN PHASE RULES (When to Run):
    --------------------------------
    The Learn phase should be run in the following situations:
    
    1. NEW SCENARIO:
       - Starting a completely new test scenario
       - No existing raw_logs/app_json_<suffix>.json exists
    
    2. UNRESOLVED STEPS:
       - After Generate phase produces an unresolved report with >0 unresolved steps
       - The unresolved report indicates locators are missing for certain UI elements
       - The workflow.json contains UNRESOLVED nodes that need to be resolved
    
    3. UI CHANGES (MUST run Learn when):
       - New UI controls appear in the application
       - UI controls are removed from the application
       - Page structure changes (layout, navigation, DOM hierarchy)
       - After application upgrades/redesigns that affect element locators
       - When existing locators become stale or unreliable
    
    4. LOCATOR COVERAGE GAPS:
       - When navigation_locator.json is incomplete for a new user flow
       - When reusable_components.json lacks component definitions
       - When slim_locator_<suffix>.json is missing entries
    
    WHEN NOT TO RUN LEARN:
    ----------------------
    Do NOT run Learn phase for:
      - Locator-only updates (e.g., selector string changes without UI changes)
      - Updating existing locator values when UI structure hasn't changed
      - Fixing broken selectors due to minor attribute changes
      - Adding data-testid or other stable attributes to existing elements
    
    For locator-only updates, instead:
      1. Manually edit navigation_locator.json or slim_locator_<suffix>.json
      2. Re-run Generate phase to regenerate downstream artifacts
    
    WORKFLOW INTEGRATION:
    ---------------------
    After Learn phase completes:
      1. Run Inspect phase to analyze the captured data
      2. Run Model phase to extract locators and components
      3. Run Assert phase to generate tstc_initial.md
      4. Run Generate phase to produce enriched artifacts
         - If Generate reports unresolved steps, return to Learn phase
         - Focus recording on the specific unresolved UI elements
      5. Run Evolve phase for any post-generation refinements
    
    OUTPUTS:
    --------
      - raw_logs/app_json_<suffix>.json: Browser interaction event log
      - raw_logs/app_json_<suffix>_screens/: Screenshot directory
      - raw_logs/screens_ocr_<suffix>.json: OCR results (if --run-ocr)
    """
    print(f"\n[Learn] Project={project} Scenario={suffix}")
    repo_root = Path(__file__).resolve().parent.parent

    if not project.exists():
        print(f"Project directory does not exist: {project}")
        raise SystemExit(2)

    raw_logs = project / "raw_logs"
    raw_logs.mkdir(parents=True, exist_ok=True)
    json_log = raw_logs / f"app_json_{suffix}.json"
    screens_dir = raw_logs / f"app_json_{suffix}_screens"
    ocr_file = raw_logs / f"screens_ocr_{suffix}.json"

    print(f"Expected JSON event log: {json_log}")
    print(f"Expected screenshots dir: {screens_dir}")

    cmd = [
        "node",
        "codegen_with_screenshots.js",
        "--project",
        str(project),
        "--scenario",
        suffix,
    ]
    if url:
        cmd += ["--url", url]

    _run(cmd, repo_root)

    if not json_log.exists():
        print(f"JSON event log not found after recording: {json_log}")
    else:
        print(f"Recorded JSON event log: {json_log}")
    if not screens_dir.exists():
        print(f"Screenshots directory not found after recording: {screens_dir}")
    else:
        print(f"Screenshots captured under: {screens_dir}")

    if run_ocr:
        print("\n[Learn] Running generate_screens_ocr ...")
        ocr_cmd = [
            sys.executable,
            "-m",
            "src.generate_screens_ocr",
            "--project",
            str(project),
            "--scenario-suffix",
            suffix,
        ]
        if ocr_overwrite:
            ocr_cmd.append("--overwrite")
        _run(ocr_cmd, repo_root)
        if ocr_file.exists():
            print(f"OCR summary written to: {ocr_file}")


def run_inspect(
    project: Path,
    suffix: str,
    llm: Optional[str],
    embeddings_path: Optional[str],
    embed_config: Optional[str],
    embed_provider: Optional[str],
    embed_model: Optional[str],
    analysis_path: Optional[str],
    llm_config: Optional[str],
    inspect_method: str = "original",
) -> None:
    print(f"\n[Inspect] Project={project} Scenario={suffix} (method={inspect_method})")
    repo_root = Path(__file__).resolve().parent.parent

    # If caller explicitly requested the original (subprocess) method, run the module scripts.
    if inspect_method == "original":
        common = ["--project", str(project), "--scenario-suffix", suffix]
        if embeddings_path:
            common += ["--embeddings-path", embeddings_path]
        if analysis_path:
            common += ["--analysis-path", analysis_path]
        if embed_config:
            common += ["--embed-config", embed_config]
        if embed_provider:
            common += ["--embed-provider", embed_provider]
        if embed_model:
            common += ["--embed-model", embed_model]

        if llm:
            _run([sys.executable, "-m", "src.generate_scenario_doc", *common, "--llm", llm] + (["--llm-config", llm_config] if llm_config else []), repo_root)
            _run([sys.executable, "-m", "src.generate_business_rules", *common, "--llm", llm] + (["--llm-config", llm_config] if llm_config else []), repo_root)
            _run([sys.executable, "-m", "src.generate_roles", *common, "--llm", llm] + (["--llm-config", llm_config] if llm_config else []), repo_root)
            _run([sys.executable, "-m", "src.generate_app_flow", *common, "--format", "md", "--llm", llm] + (["--llm-config", llm_config] if llm_config else []), repo_root)
        else:
            _run([sys.executable, "-m", "src.generate_scenario_doc", *common], repo_root)
            _run([sys.executable, "-m", "src.generate_business_rules", *common], repo_root)
            _run([sys.executable, "-m", "src.generate_roles", *common], repo_root)
            _run([sys.executable, "-m", "src.generate_app_flow", *common, "--format", "md"], repo_root)
        print("\n[Inspect] Completed original subprocess-based generation.")
        return

    # For updated/local inspect flow, delegate to `src.local_inspect` via subprocess.
    # `local_inspect` is responsible for running the local-module-based generation if available.
    common = ["--project", str(project), "--scenario-suffix", suffix]
    if embeddings_path:
        common += ["--embeddings-path", embeddings_path]
    if analysis_path:
        common += ["--analysis-path", analysis_path]
    if embed_config:
        common += ["--embed-config", embed_config]
    if embed_provider:
        common += ["--embed-provider", embed_provider]
    if embed_model:
        common += ["--embed-model", embed_model]
    if llm:
        common += ["--llm", llm]
    if llm_config:
        common += ["--llm-config", llm_config]

    _run([sys.executable, "-m", "src.local_inspect", *common], repo_root)
    print("\n[Inspect] Completed local_inspect subprocess invocation.")
    return

def run_model(project: Path, suffix: str, llm: Optional[str], llm_config: Optional[str]) -> None:
    print(f"\n[Model] Project={project} Scenario={suffix}")
    repo_root = Path(__file__).resolve().parent.parent

    from .rawlog_reader import resolve_raw_log_path
    raw_json = resolve_raw_log_path(project / "raw_logs" / f"app_json_{suffix}.json")
    raw_js = project / "raw_logs" / f"app_json_{suffix}.js"
    alias_map = project / "config" / "alias_mapping.json"
    global_dir = project / "global"
    global_dir.mkdir(parents=True, exist_ok=True)
    loc_dir = project / "locators"
    loc_dir.mkdir(parents=True, exist_ok=True)
    locator_json = global_dir / "navigation_locator.json"

    flow_dir = project / "functional" / "app_flows"
    flow_dir.mkdir(parents=True, exist_ok=True)
    flow_in = flow_dir / f"app_flow_{suffix}.md"
    flow_enriched = flow_dir / f"app_flow_enriched_{suffix}.md"

    scen_path = project / "functional" / "scenarios" / f"scenario_{suffix}.txt"
    components_json = global_dir / "reusable_components.json"
    raw_logs_dir = project / "raw_logs"
    screens_catalog = global_dir / "screens.json"

    if raw_json.exists():
        raw_log = raw_json
        print(f"Using JSON event log: {raw_log}")
    elif raw_js.exists():
        raw_log = raw_js
        print(f"Using JavaScript codegen log: {raw_log}")
    else:
        print(f"Missing raw log file: neither {raw_json} nor {raw_js} exists")
        raise SystemExit(2)

    if not flow_in.exists():
        print(f"Missing app flow file: {flow_in}")
        raise SystemExit(2)

    (project / "config").mkdir(parents=True, exist_ok=True)
    _run([
        sys.executable, "-m", "src.generate_alias_mapping",
        "--project", str(project),
        "--input", str(raw_log),
        "--merge", str(alias_map),
    ], repo_root)

    codegen_cmd = [
        sys.executable, "-m", "src.codegen_to_json",
        "--project", str(project),
        "--input", str(raw_log),
        "--mapping", str(alias_map),
        "--out", str(locator_json),
        "--merge", str(locator_json),
    ]
    screens_dir = project / "raw_logs" / f"app_json_{suffix}_screens"
    if screens_dir.exists():
        codegen_cmd += ["--screens-dir", str(screens_dir)]
    _run(codegen_cmd, repo_root)
    
    #gen_screens_cmd = [
    #    sys.executable, "-m", "src.generate_screens_json",
    #    "--raw-logs", str(raw_logs_dir),
    #    "--ocr-folder", str(raw_logs_dir),
    #    "--output", str(screens_catalog),
    #]
    # _run(gen_screens_cmd, repo_root)

    #enrich_nav_cmd = [
    #    sys.executable, "-m", "src.enrich_navigation_locator",
    #    "--project", str(project),
    #    "--locator", str(locator_json),
    #   "--out", str(locator_json),
    #]
    #if llm:
    #    enrich_nav_cmd += ["--llm", llm]
    #if llm_config:
    #    enrich_nav_cmd += ["--llm-config", llm_config]
    #_run(enrich_nav_cmd, repo_root)

    cmd_enrich = [
        sys.executable, "-m", "src.enrich_app_flow",
        "--project", str(project),
        "--scenario-suffix", suffix,
        "--locator", str(locator_json),
        "--in", str(flow_in),
        "--out", str(flow_enriched),
    ]
    if llm:
        cmd_enrich += ["--llm", llm]
    if llm_config:
        cmd_enrich += ["--llm-config", llm_config]
    _run(cmd_enrich, repo_root)

    _run([
        sys.executable, "-m", "src.generate_component_registry",
        "--project", str(project),
        "--input-dir", str(loc_dir),
        "--registry", str(components_json),
        "--mode", "merge",
    ], repo_root)

    if not scen_path.exists():
        print(f"Missing scenario notes: {scen_path}")
        raise SystemExit(2)
    filter_cmd = [
        sys.executable, "-m", "src.filter_context",
        "--project", str(project),
        "--scenarios", str(scen_path),
        "--flow", str(flow_enriched),
        "--locator", str(locator_json),
        "--components", str(components_json),
        "--locator-out", str(project / "locators" / f"slim_locator_{suffix}.json"),
    ]
    # Pass raw log for precise selector/text matching when available
    from .rawlog_reader import resolve_raw_log_path
    raw_log_for_filter = resolve_raw_log_path(project / "raw_logs" / f"app_json_{suffix}.json")
    if raw_log_for_filter.exists():
        filter_cmd += ["--raw-log", str(raw_log_for_filter)]
    _run(filter_cmd, repo_root)


def run_assert(
    project: Path,
    suffix: str,
    llm: Optional[str],
    mcp_url: Optional[str],
    mcp_endpoint: Optional[str],
    mcp_inspect_endpoint: Optional[str],
    mcp_llm: Optional[str],
    llm_config: Optional[str],
    include_data: bool = False,
) -> None:
    """
    ASSERT Phase (New ASSERT/GENERATE Architecture)
    ------------------------------------------------
    ASSERT phase produces ONLY:
      - tstc_initial.md (Test Scenarios & Test Cases - initial)
      - scenario families
      - client-reviewed functional steps
    
    ASSERT does NOT produce tstc_enriched - that is now part of GENERATE phase.
    This separation ensures:
      - ASSERT artifacts are stable and client-reviewable
      - GENERATE can be re-run independently with updated locators
      - No filtering of scenarios occurs in ASSERT
    """
    print(f"\n[Assert] Project={project} Scenario={suffix}")
    repo_root = Path(__file__).resolve().parent.parent

    func_dir = project / "functional"
    scen_dir = func_dir / "scenarios"
    flow_dir = func_dir / "app_flows"
    br_dir = func_dir / "business_rules"
    roles_dir = func_dir / "roles"

    scen_doc = scen_dir / f"scenario_doc_{suffix}.md"
    scen_txt = scen_dir / f"scenario_{suffix}.txt"
    flow_raw = flow_dir / f"app_flow_{suffix}.md"
    flow_enriched = flow_dir / f"app_flow_enriched_{suffix}.md"
    business_rules = br_dir / f"business_rules_{suffix}.md"
    roles = roles_dir / f"roles_{suffix}.md"

    global_dir = project / "global"
    global_dir.mkdir(parents=True, exist_ok=True)
    loc_dir = project / "locators"
    locator_nav = global_dir / "navigation_locator.json"
    components_json = global_dir / "reusable_components.json"
    slim_locator = loc_dir / f"slim_locator_{suffix}.json"

    tstc_dir = project / "tstc"
    tstc_dir.mkdir(parents=True, exist_ok=True)
    tstc_initial = tstc_dir / f"tstc_initial_{suffix}.md"

    missing = []
    for p in [scen_doc, scen_txt, flow_raw, flow_enriched, business_rules, roles, slim_locator, locator_nav, components_json]:
        if not p.exists():
            missing.append(str(p))
    if missing:
        print("Missing required inputs for Assert phase:")
        for m in missing:
            print(f"   - {m}")
        raise SystemExit(2)

    # Generate tstc_initial.md only
    cmd_init = [
        sys.executable, "-m", "src.generate_ts_tc_initial",
        "--project", str(project),
        "--functional", str(scen_doc),
        "--scenarios", str(scen_txt),
        "--flow", str(flow_raw),
        "--business-rules", str(business_rules),
        "--roles", str(roles),
        "--out", str(tstc_initial),
    ]
    if llm:
        cmd_init += ["--llm", llm]
    if llm_config:
        cmd_init += ["--llm-config", llm_config]
    if include_data:
        cmd_init += ["--include-data"]
    _run(cmd_init, repo_root)

    print(f"ASSERT phase complete. Output: {tstc_initial}")


def run_generate(
    project: Path,
    suffix: str,
    llm: Optional[str],
    llm_config: Optional[str],
    ts: bool,
    allow_unresolved: bool = True,
    fail_on_unresolved: bool = False,
    unresolved_threshold: float = 1.0,
) -> None:
    """
    GENERATE Phase (New ASSERT/GENERATE Architecture)
    --------------------------------------------------
    GENERATE phase produces:
      - tstc_enriched.md (with UNRESOLVED annotations, never filtering)
      - workflow.json
      - workflow POM files
      - spec files
      - stepdefs
      - playwright executor scripts
    
    Handles unresolved steps gracefully:
      - Steps that cannot map to UI controls get <<UNRESOLVED: ...>> annotations
      - Scenarios are NEVER deleted or skipped
      - Workflow nodes include type: "UNRESOLVED" for downstream handlers
      - Generated code uses TODO comments and test.skip for unresolved steps
    
    CLI flags:
      --allow-unresolved: Allow pipeline to complete with unresolved steps (default: True)
      --fail-on-unresolved: Fail pipeline if any unresolved steps exist (default: False)
      --unresolved-threshold: Fail if unresolved percentage exceeds this value (0.0-1.0)
    
    SELECTIVE REGENERATION (Future Enhancement)
    -------------------------------------------
    When locators are updated (after new Learn cycle), regeneration should be selective:
    
    1. AFFECTED SCENARIO DETECTION:
       - Compare old vs new locator files (slim_locator, navigation_locator)
       - Identify which scenario families reference changed locators
       - Only regenerate workflow/POM/spec/stepdef for affected scenarios
    
    2. SCENARIO FAMILY TRACKING:
       - Each scenario suffix (e.g., s001) represents a scenario family
       - Artifacts are keyed by suffix: workflow_s001.json, tstc_enriched_s001.md, etc.
       - Regeneration is scoped to the family level, not individual steps
    
    3. REGENERATION TRIGGERS:
       - Locator changes: Compare JSON diffs, identify affected element IDs
       - Component registry updates: Check which workflows reference changed components
       - TSTC changes: If tstc_initial changes, regenerate downstream artifacts
    
    4. IMPLEMENTATION APPROACH:
       - Store artifact hashes in a manifest file (e.g., .generate_manifest.json)
       - On Generate, compare input file hashes against manifest
       - Skip generation steps if inputs unchanged and outputs exist
       - Force full regeneration with --force-regenerate flag
    
    Example manifest structure:
      {
        "s001": {
          "tstc_initial_hash": "abc123",
          "slim_locator_hash": "def456",
          "last_generated": "2024-01-15T10:30:00Z",
          "outputs": ["tstc_enriched_s001.md", "s001.workflow.json", ...]
        }
      }
    """
    print(f"\n[Generate] Project={project} Scenario={suffix}")
    repo_root = Path(__file__).resolve().parent.parent

    global_dir = project / "global"
    global_dir.mkdir(parents=True, exist_ok=True)
    
    # Input files
    tstc_initial = project / "tstc" / f"tstc_initial_{suffix}.md"
    slim_locator = project / "locators" / f"slim_locator_{suffix}.json"
    registry_json = global_dir / "reusable_components.json"
    locator_nav = global_dir / "navigation_locator.json"
    
    # Output files
    tstc_enriched = project / "tstc" / f"tstc_enriched_{suffix}.md"

    features_dir = project / "features"
    steps_dir = project / "steps"
    pom_root = project
    specs_dir = project / "tests"
    test_data_json = project / "data" / f"test_data_{suffix}.json"
    workflow_dir = project / "workflows"
    unresolved_report_path = project / "reports" / f"unresolved_report_{suffix}.json"

    # Check for tstc_initial (from ASSERT phase)
    if not tstc_initial.exists():
        print(f"Missing tstc_initial: {tstc_initial}")
        raise SystemExit(2)

    missing = []
    for p in [slim_locator, registry_json]:
        if not p.exists():
            missing.append(str(p))
    if missing:
        print("Missing required inputs for Generate phase:")
        for m in missing:
            print(f"   - {m}")
        raise SystemExit(2)

    # Create output directories
    features_dir.mkdir(parents=True, exist_ok=True)
    steps_dir.mkdir(parents=True, exist_ok=True)
    specs_dir.mkdir(parents=True, exist_ok=True)
    workflow_dir.mkdir(parents=True, exist_ok=True)
    (project / "ui_components").mkdir(parents=True, exist_ok=True)
    (project / "utils").mkdir(parents=True, exist_ok=True)
    (project / "reports").mkdir(parents=True, exist_ok=True)
    test_data_json.parent.mkdir(parents=True, exist_ok=True)

    # Seed test_data_json with extracted data from codegen_to_json (if available)
    # This bridges the gap between Model phase (codegen_to_json writes to locators/)
    # and Generate phase (downstream tools use data/ directory)
    extracted_test_data_file = project / "locators" / f"test_data_extracted_{suffix}.json"
    if extracted_test_data_file.exists():
        try:
            import json
            extracted_data = json.loads(extracted_test_data_file.read_text(encoding="utf-8"))
            existing_data = {}
            if test_data_json.exists():
                existing_data = json.loads(test_data_json.read_text(encoding="utf-8"))
            # Merge: extracted data provides initial values, existing data takes precedence
            merged_data = {**extracted_data, **existing_data}
            test_data_json.write_text(json.dumps(merged_data, indent=2), encoding="utf-8")
            print(f"✅ Seeded test data with extracted values from {extracted_test_data_file}")
            print(f"   Route params/test data keys: {list(extracted_data.keys())}")
        except Exception as e:
            print(f"⚠️ Could not seed test data from {extracted_test_data_file}: {e}")

    # Step 1: Generate tstc_enriched.md (with UNRESOLVED annotations, never filtering)
    print("\n[Generate] Enriching TSTC...")
    cmd_enrich = [
        sys.executable, "-m", "src.generate_ts_tc_enriched",
        "--project", str(project),
        "--input", str(tstc_initial),
        "--locator", str(slim_locator),
        "--out", str(tstc_enriched),
        "--no-filter",  # Never filter scenarios
    ]
    if llm:
        cmd_enrich += ["--llm", llm]
    if llm_config:
        cmd_enrich += ["--llm-config", llm_config]
    _run(cmd_enrich, repo_root)

    # Step 2: Generate workflow.json
    print("\n[Generate] Generating workflow JSON...")
    cmd_workflow = [
        sys.executable, "-m", "src.workflow_from_tstc",
        "--project", str(project),
        "--scenario-suffix", suffix,
        "--input", str(tstc_enriched),
        "--locator", str(slim_locator),
        "--workflow-dir", str(workflow_dir),
    ]
    _run(cmd_workflow, repo_root)

    # Step 3: Generate unresolved report
    print("\n[Generate] Generating unresolved steps report...")
    unresolved_count = _generate_unresolved_report(
        workflow_dir / f"{suffix}.workflow.json",
        unresolved_report_path,
        project_path=project,
        suffix=suffix
    )
    
    # Check unresolved thresholds
    if unresolved_count > 0:
        print(f"Found {unresolved_count} unresolved step(s)")
        if fail_on_unresolved:
            print("Pipeline failed: --fail-on-unresolved is set")
            raise SystemExit(1)

    try:
        ui_cmd = [
            sys.executable, "-m", "src.generate_ui_components",
            "--project", str(project),
            "--out-dir", str(project),
            "--mode", "smart",
            "--registry", str(registry_json),
        ]
        if ts:
            ui_cmd += ["--ts"]
        _run(ui_cmd, repo_root)
    except Exception:
        pass
    try:
        utils_cmd = [
            sys.executable, "-m", "src.generate_utils",
            "--project", str(project),
            "--out-dir", str(project),
            "--mode", "smart",
            "--registry", str(registry_json),
        ]
        if ts:
            utils_cmd += ["--ts"]
        _run(utils_cmd, repo_root)
    except Exception:
        pass

    feature_out = features_dir / (Path(tstc_enriched).stem + ".feature")
    cmd_gherkin = [
        sys.executable, "-m", "src.gherkin_from_tstc",
        "--project", str(project),
        "--tstc", str(tstc_enriched),
        "--out", str(feature_out),
        "--registry", str(registry_json),
        "--locator", str(slim_locator),
        "--auto-examples",
        "--test-data-out", str(test_data_json),
        "--test-data-in", str(test_data_json),
    ]
    if llm:
        cmd_gherkin += ["--llm", llm]
    if llm_config:
        cmd_gherkin += ["--llm-config", llm_config]
    _run(cmd_gherkin, repo_root)

    cmd_steps = [
        sys.executable, "-m", "src.steps_from_gherkin",
        "--project", str(project),
        "--features", str(features_dir),
        "--registry", str(registry_json),
        "--locator", str(slim_locator),
        "--out-dir", str(steps_dir),
        "--generate-test-data",
        "--test-data-out", str(test_data_json),
    ]
    if llm:
        cmd_steps += ["--llm", llm]
    if llm_config:
        cmd_steps += ["--llm-config", llm_config]
    if ts:
        cmd_steps += ["--ts"]
    _run(cmd_steps, repo_root)

    cmd_pom = [
        sys.executable, "-m", "src.pom_generator",
        "--project", str(project),
        "--features", str(features_dir),
        "--locator", str(slim_locator),
        "--out-dir", str(pom_root),
        "--registry", str(registry_json),
        "--generate-test-data",
        "--test-data-out", str(test_data_json),
    ]
    if ts:
        cmd_pom += ["--ts"]
    _run(cmd_pom, repo_root)

    try:
        reuse_index_path = global_dir / "reuse_index.json"
        _run([
            sys.executable, "-m", "src.reuse_index",
            "--registry", str(registry_json),
            "--locator-json", str(slim_locator),
            "--out", str(reuse_index_path),
        ], repo_root)
        stepdefs_file = steps_dir / ("steps.generated.ts" if ts else "steps.generated.js")
        rewriter_cmd = [
            sys.executable, "-m", "src.reuse_rewriter",
            "--stepdefs", str(stepdefs_file),
            "--poms", str(project / "pages"),
            "--utils", str(project / "utils"),
            "--reuse-index", str(reuse_index_path),
        ]
        if ts:
            rewriter_cmd += ["--ts"]
        _run(rewriter_cmd, repo_root)
    except Exception:
        pass

    try:
        support_dir = steps_dir / "support"
        support_dir.mkdir(parents=True, exist_ok=True)

        data_dir = project / "data"
        gen_dir = project / "test_data"
        try:
            rel_data_dir = os.path.relpath(data_dir.resolve(), support_dir.resolve()).replace("\\", "/")
        except Exception:
            rel_data_dir = "../../data"
        try:
            rel_gen_dir = os.path.relpath(gen_dir.resolve(), support_dir.resolve()).replace("\\", "/")
        except Exception:
            rel_gen_dir = "../../test_data"

        if ts:
            loader_lines = [
                "import { Before } from '@cucumber/cucumber';",
                "declare const require: any;",
                "const BASE_DATA_DIR = '" + rel_data_dir + "';",
                "const BASE_GEN_DIR = '" + rel_gen_dir + "';",
                "function tryLoad(path: string): any {",
                "  try { const mod = require(path); return (mod && (mod.default ?? mod)); } catch (e) { return undefined; }",
                "}",
                "Before(function (scenario: any) {",
                "  const world: any = this as any;",
                "  let uri = '';",
                "  if (scenario && (scenario as any).pickle && (scenario as any).pickle.uri) {",
                "    uri = (scenario as any).pickle.uri;",
                "  } else if ((world as any).pickle && (world as any).pickle.uri) {",
                "    uri = (world as any).pickle.uri;",
                "  }",
                "  let suffix: string | undefined;",
                "  const m = uri && uri.match(/tstc_enriched_(.+?)\\.feature$/);",
                "  if (m) { suffix = m[1]; }",
                "  let testData: any;",
                "  if (suffix) {",
                "    testData = tryLoad(`${BASE_DATA_DIR}/test_data_${suffix}.json`) ||",
                "               tryLoad(`${BASE_GEN_DIR}/test_data_${suffix}.json`);",
                "  }",
                "  if (!testData) {",
                "    testData = tryLoad(`${BASE_DATA_DIR}/test_data.json`) ||",
                "               tryLoad(`${BASE_GEN_DIR}/test_data.json`) || {};",
                "  }",
                "  world.testData = testData;",
                "});",
                "",
            ]
            loader = "\n".join(loader_lines)
            (support_dir / "test_data_loader.ts").write_text(loader, encoding="utf-8")
        else:
            loader_lines = [
                "const { Before } = require('@cucumber/cucumber');",
                "const BASE_DATA_DIR = '" + rel_data_dir + "';",
                "const BASE_GEN_DIR = '" + rel_gen_dir + "';",
                "function tryLoad(path) {",
                "  try { const mod = require(path); return (mod && (mod.default ?? mod)); } catch (e) { return undefined; }",
                "}",
                "Before(function (scenario) {",
                "  const world = this;",
                "  let uri = '';",
                "  if (scenario && scenario.pickle && scenario.pickle.uri) {",
                "    uri = scenario.pickle.uri;",
                "  } else if (world && world.pickle && world.pickle.uri) {",
                "    uri = world.pickle.uri;",
                "  }",
                "  let suffix;",
                "  const m = uri && uri.match(/tstc_enriched_(.+?)\\.feature$/);",
                "  if (m) { suffix = m[1]; }",
                "  let testData;",
                "  if (suffix) {",
                "    testData = tryLoad(`${BASE_DATA_DIR}/test_data_${suffix}.json`) ||",
                "               tryLoad(`${BASE_GEN_DIR}/test_data_${suffix}.json`);",
                "  }",
                "  if (!testData) {",
                "    testData = tryLoad(`${BASE_DATA_DIR}/test_data.json`) ||",
                "               tryLoad(`${BASE_GEN_DIR}/test_data.json`) || {};",
                "  }",
                "  world.testData = testData;",
                "});",
                "",
            ]
            loader = "\n".join(loader_lines)
            (support_dir / "test_data_loader.js").write_text(loader, encoding="utf-8")

        if ts:
            hooks_lines = [
                "import { BeforeAll, Before, After, AfterAll } from '@cucumber/cucumber';",
                "import { firefox, Browser, Page } from '@playwright/test';",
                "",
                "const BASE_URL = process.env.BASE_URL || 'http://localhost:3000';",
                "let browser: Browser;",
                "",
                "BeforeAll(async function () {",
                "  browser = await firefox.launch({ headless: false });",
                "});",
                "",
                "Before(async function () {",
                "  const context = await browser.newContext();",
                "  const page = await context.newPage();",
                "  await page.goto(BASE_URL);",
                "  (this as any).page = page;",
                "});",
                "",
                "After(async function () {",
                "  const world: any = this as any;",
                "  const page: Page | undefined = world.page;",
                "  if (page) {",
                "    const ctx = page.context();",
                "    await page.close();",
                "    await ctx.close();",
                "  }",
                "});",
                "",
                "AfterAll(async function () {",
                "  if (browser) {",
                "    await browser.close();",
                "  }",
                "});",
                "",
            ]
            (support_dir / "hooks.ts").write_text("\n".join(hooks_lines), encoding="utf-8")
        else:
            hooks_lines = [
                "const { BeforeAll, Before, After, AfterAll } = require('@cucumber/cucumber');",
                "const { firefox } = require('@playwright/test');",
                "",
                "const BASE_URL = process.env.BASE_URL || 'http://localhost:3000';",
                "let browser;",
                "",
                "BeforeAll(async function () {",
                "  browser = await firefox.launch({ headless: false });",
                "});",
                "",
                "Before(async function () {",
                "  const context = await browser.newContext();",
                "  const page = await context.newPage();",
                "  this.page = page;",
                "  await page.goto(BASE_URL);",
                "});",
                "",
                "After(async function () {",
                "  const page = this.page;",
                "  if (page) {",
                "    const ctx = page.context && page.context();",
                "    await page.close();",
                "    if (ctx && ctx.close) {",
                "      await ctx.close();",
                "    }",
                "  }",
                "});",
                "",
                "AfterAll(async function () {",
                "  if (browser) {",
                "    await browser.close();",
                "  }",
                "});",
                "",
            ]
            (support_dir / "hooks.js").write_text("\n".join(hooks_lines), encoding="utf-8")
    except Exception:
        pass

    try:
        rel_loc = os.path.relpath(slim_locator.resolve(), specs_dir.resolve()).replace("\\", "/")
    except Exception:
        rel_loc = "../locators/" + slim_locator.name
    if not rel_loc.startswith("."):
        rel_loc = "./" + rel_loc
    try:
        rel_td = os.path.relpath(test_data_json.resolve(), specs_dir.resolve()).replace("\\", "/")
    except Exception:
        rel_td = f"../data/test_data_{suffix}.json"
    if not rel_td.startswith("."):
        rel_td = "./" + rel_td
    pom_dir = project / "pages"
    cmd_specs = [
        sys.executable, "-m", "src.pw_spec_from_gherkin",
        "--project", str(project),
        "--features", str(feature_out),
        "--locator-import-path", rel_loc,
        "--out-dir", str(specs_dir),
        "--locator", str(slim_locator),
        "--pom-dir", str(pom_dir),
        "--registry", str(registry_json),
        "--use-registry-pom",
        "--test-data-import-path", rel_td,
    ]

    if ts:
        cmd_specs += ["--ts"]
    _run(cmd_specs, repo_root)

    try:
        fixtures_candidates = [
            test_data_json,
            project / "data" / "test_data.json",
            project / "test_data" / f"test_data_{suffix}.json",
            project / "test_data" / "test_data.json",
        ]
        fixtures_path = None
        for fp in fixtures_candidates:
            if fp.exists():
                fixtures_path = fp
                break

        reg_cmd = [
            sys.executable, "-m", "src.generate_component_registry",
            "--input-dir", str(project / "locators"),
            "--registry", str(global_dir / "reusable_components.json"),
            "--stepdefs-dir", str(steps_dir),
            "--pom-dir", str(project / "pages"),
            "--utils-dir", str(project / "utils"),
            "--features-dir", str(features_dir),
            "--ui-components-dir", str(project / "ui_components"),
            "--fixtures-code-dir", str(steps_dir / "support"),
        ]
        if fixtures_path and fixtures_path.exists():
            reg_cmd += ["--fixtures", str(fixtures_path)]
        _run(reg_cmd, repo_root)
    except Exception:
        pass

    try:
        cuke_cmd = [
            sys.executable, "-m", "src.cucumber_config_from_registry",
            "--project", str(project),
            "--out-dir", str(project),
        ]
        if ts:
            cuke_cmd += ["--ts"]
        _run(cuke_cmd, repo_root)
    except Exception:
        pass


def run_evolve(project: Path, suffix: str, force_locators: bool = False) -> None:
    print(f"\n[Evolve] Project={project} Scenario={suffix}")
    repo_root = Path(__file__).resolve().parent.parent

    global_dir = project / "global"
    global_dir.mkdir(parents=True, exist_ok=True)

    try:
        _run([
            sys.executable, "-m", "src.merge_roles",
            "--project", str(project),
            "--scenario-suffix", suffix,
        ], repo_root)
    except Exception:
        pass

    try:
        _run([
            sys.executable, "-m", "src.merge_business_rules",
            "--project", str(project),
            "--scenario-suffix", suffix,
        ], repo_root)
    except Exception:
        pass

    try:
        cmd = [
            sys.executable, "-m", "src.merge_locators",
            "--project", str(project),
            "--scenario-suffix", suffix,
            "--out", str(global_dir / "navigation_locator.json"),
        ]
        if force_locators:
            cmd.append("--force")
        _run(cmd, repo_root)
    except Exception:
        pass

    try:
        raw_logs_dir = project / "raw_logs"
        screens_catalog = global_dir / "screens.json"
        gen_screens_cmd = [
            sys.executable, "-m", "src.generate_screens_json",
            "--raw-logs", str(raw_logs_dir),
            "--ocr-folder", str(raw_logs_dir),
            "--output", str(screens_catalog),
        ]
        _run(gen_screens_cmd, repo_root)
    except Exception:
        pass


def main():
    ap = argparse.ArgumentParser(description="E2E Orchestrator")
    ap.add_argument("--mode", required=True, choices=["Learn", "Inspect", "Model", "Assert", "Generate", "Evolve"])
    ap.add_argument("--project", default=None, help="Project name (default: read from config/runtime_config.json)")
    ap.add_argument("--scenario-suffix", required=True)

    # LLM flags (optional, forwarded when present)
    ap.add_argument("--llm", required=False, help="LLM provider name or hint (e.g., openrouter)")
    ap.add_argument("--llm-config", required=False, help="Path to llm_config.json; clients use defaults if omitted")

    # Learn-only flags
    ap.add_argument("--url", required=False, help="Learn: base URL to open in the recorder (e.g., http://localhost:3000)")
    ap.add_argument("--run-ocr", action="store_true", help="Learn: run generate_screens_ocr after recording")
    ap.add_argument("--ocr-overwrite", action="store_true", help="Learn: overwrite existing screens_ocr_<suffix>.json when running OCR")

    # Inspect-only flags
    ap.add_argument("--embeddings-path", required=False, help="Override path to functional_doc_embeddings.lance")
    ap.add_argument("--analysis-path", required=False, help="Path to functional_doc_analysis.json to use as fallback context")
    ap.add_argument("--embed-config", required=False, default="config/embeddings_config.json")
    ap.add_argument("--embed-provider", required=False)
    ap.add_argument("--embed-model", required=False)
    ap.add_argument("--inspect-method", required=False, choices=["original", "updated"], default="original",
                    help="Inspect: choose generation implementation ('original' uses subprocess module invocations; 'updated' uses local-module flow)")

    # Assert-only MCP flags (optional)
    ap.add_argument("--mcp-url", required=False)
    ap.add_argument("--mcp-endpoint", required=False)
    ap.add_argument("--mcp-inspect-endpoint", required=False)
    ap.add_argument("--mcp-llm", required=False)

    # Assert-only flags
    ap.add_argument("--include-data", action="store_true", default=False,
                    help="Assert: Include literal test data in TSTC steps instead of placeholders")

    # Generate-only flags
    ap.add_argument("--ts", action="store_true", help="Emit TypeScript POM/specs/steps where supported")
    ap.add_argument("--allow-unresolved", action="store_true", default=True,
                    help="Generate: Allow pipeline to complete even with unresolved steps (default: True)")
    ap.add_argument("--fail-on-unresolved", action="store_true", default=False,
                    help="Generate: Fail the pipeline if any unresolved steps exist")
    ap.add_argument("--unresolved-threshold", type=float, default=1.0,
                    help="Generate: Fail if unresolved percentage exceeds this value (0.0-1.0, default: 1.0)")

    # Evolve-only flags
    ap.add_argument("--force-locators", action="store_true", help="Evolve: overwrite conflicting locators with scenario version")

    args = ap.parse_args()

    project = Path(resolve_project(args.project))
    project.mkdir(parents=True, exist_ok=True)

    if args.mode == "Learn":
        run_learn(
            project,
            args.scenario_suffix,
            getattr(args, "url", None),
            getattr(args, "run_ocr", False),
            getattr(args, "ocr_overwrite", False),
        )
    elif args.mode == "Inspect":
        if not args.llm:
            ap.error("--llm is required for Inspect mode")
        run_inspect(
            project,
            args.scenario_suffix,
            getattr(args, "llm", None),
            getattr(args, "embeddings_path", None),
            getattr(args, "embed_config", None),
            getattr(args, "embed_provider", None),
            getattr(args, "embed_model", None),
            getattr(args, "analysis_path", None),
            getattr(args, "llm_config", None),
            getattr(args, "inspect_method", "original"),
        )
    elif args.mode == "Model":
        run_model(project, args.scenario_suffix, getattr(args, "llm", None), getattr(args, "llm_config", None))
    elif args.mode == "Assert":
        run_assert(
            project,
            args.scenario_suffix,
            getattr(args, "llm", None),
            getattr(args, "mcp_url", None),
            getattr(args, "mcp_endpoint", None),
            getattr(args, "mcp_inspect_endpoint", None),
            getattr(args, "mcp_llm", None),
            getattr(args, "llm_config", None),
            include_data=getattr(args, "include_data", False),
        )
    elif args.mode == "Generate":
        run_generate(
            project,
            args.scenario_suffix,
            getattr(args, "llm", None),
            getattr(args, "llm_config", None),
            getattr(args, "ts", False),
            allow_unresolved=getattr(args, "allow_unresolved", True),
            fail_on_unresolved=getattr(args, "fail_on_unresolved", False),
            unresolved_threshold=getattr(args, "unresolved_threshold", 1.0),
        )
    elif args.mode == "Evolve":
        run_evolve(project, args.scenario_suffix, force_locators=getattr(args, "force_locators", False))
    else:
        raise SystemExit(f"Mode not implemented yet: {args.mode}")


if __name__ == "__main__":
    main()
