#!/usr/bin/env python3
"""
e2e_workflow_orchestrator.py (Generate-only)
--------------------------------------------
Standalone orchestrator to test the *upgraded Generate pipeline*:

# 0) generate_ui_components
# 1) generate_utils
2) workflow_from_tstc            
3) pom_from_workflow            
4) specs_from_pom                
5) gherkin_from_workflow  (generates Gherkin directly from workflow JSON)
5.1) testdata_binder             
# 6) steps_from_gherkin (will use generic steps)
7) reuse_index
# 8) reuse_rewriter (not being run)
# 9) generate_component_registry (not being run)
# 10) cucumber_config_from_registry (replaced by generate_runtime_support)
# 10) generate_runtime_support (not required as the files are part of framework and present in engine folder)

Invocation style: python -m src.<module>   (Option 2)
Fails fast on first error (Option A).

This file intentionally contains ONLY Generate mode.
Once validated, you can merge this block into e2e_orchestrator.py.
"""

import argparse
import json
import subprocess

from src.project_config import resolve_project
import sys
import os
from pathlib import Path
from typing import List, Optional, Dict, Any


REPO_ROOT = Path(os.getcwd())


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
    "gherkin_from_workflow": {
        "description": "Generates Gherkin feature files from workflow JSON",
        "inputs": ["workflow.json"],
        "outputs": [".feature"]
    },
    "feature_examples_backfill": {
        "description": "Patches feature file Examples tables with values from testdata JSONs",
        "inputs": [".feature", "testdata/*.json"],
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

def run_step(
    name: str,
    cmd: List[str],
    cwd: Optional[Path] = None,
    env: Optional[Dict[str, str]] = None,
):
    """
    Run a pipeline step, fail fast on non-zero exit.
    When the command is `[sys.executable, "-m", "src.X", ...]`, dispatch
    directly to the module's main() — required inside a Nuitka exe where
    sys.executable is a stub that cannot run `python -m`.
    """
    import importlib
    import traceback as _tb

    print(f"\n[Generate:{name}]")

    # Detect: exe -m src.module [args...]
    if (
        len(cmd) >= 3
        and cmd[0] == sys.executable
        and cmd[1] == "-m"
    ):
        module_name = cmd[2]
        module_args = cmd[3:]
        print("  [direct]", module_name, *module_args)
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
                raise RuntimeError(f"Step failed: {name} (exit={code})")
        except Exception as exc:
            _tb.print_exc()
            raise RuntimeError(f"Step failed: {name} — {exc}")
        finally:
            sys.argv = old_argv
        return

    # Fallback: real subprocess (for non-Python commands)
    print("  " + " ".join(cmd))
    result = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        env=env,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"Step failed: {name} (exit={result.returncode})")


def main():
    ap = argparse.ArgumentParser(
        description="Generate-only workflow orchestrator (upgraded pipeline)."
    )
    ap.add_argument("--project", default=None, help="Project root folder (default: read from config/runtime_config.json)")
    ap.add_argument("--scenario-suffix", required=True, help="Scenario suffix, e.g., TransferFunds")
    ap.add_argument("--llm", required=True, help="LLM provider, e.g., openrouter / azure / anthropic")
    ap.add_argument("--ts", action="store_true", help="Emit TypeScript where supported")
    ap.add_argument("--python", default=sys.executable, help="Python executable to use")
    ap.add_argument("--dry-run", action="store_true", help="Print steps without executing")
    ap.add_argument("--inline-testdata", action="store_true",
                    help="Use inline actual values in Gherkin Examples table. Default: external testdata JSON lookup with key names.")
    
    # Unresolved handling arguments
    ap.add_argument("--allow-unresolved", action="store_true", default=True,
                    help="Allow pipeline to complete even with unresolved steps (default: True)")
    ap.add_argument("--fail-on-unresolved", action="store_true", default=False,
                    help="Fail the pipeline if any unresolved steps exist")
    ap.add_argument("--unresolved-threshold", type=float, default=1.0,
                    help="Fail if unresolved percentage exceeds this value (0.0-1.0, default: 1.0)")
    ap.add_argument("--allow-coverage-gaps", action="store_true", default=False,
                    help="Do not fail Generate when raw-log control coverage is below 100%%.")
    ap.add_argument("--synthesize-missing-coverage", action="store_true", default=False,
                    help="Synthesize inventory-only scenarios for untested controls (Risk 4 fix: disabled by default).")
    
    args = ap.parse_args()

    py = args.python
    project = Path(resolve_project(args.project))
    suffix = args.scenario_suffix
    llm = args.llm
    ts_flag = ["--ts"] if args.ts else []
    inline_testdata_flag = ["--inline-testdata"] if args.inline_testdata else []

    # Canonical inputs
    tstc_initial = project / "tstc" / f"tstc_initial_{suffix}.md"
    slim_locator = project / "locators" / f"slim_locator_{suffix}.json"
    
    # Canonical outputs
    tstc_enriched = project / "tstc" / f"tstc_enriched_{suffix}.md"
    registry = project / "locators" / "reusable_components.json"
    nav_locator = project / "global" / "navigation_locator.json"

    # Canonical outputs / folders
    pom_root = project / "pom"
    workflow_root = project / "workflows"
    pages_dir = pom_root / "pages"
    workflows_dir = pom_root / "workflows"
    specs_dir = project / "specs"
    features_dir = project / "features"
    steps_dir = project / "steps"
    ui_components_dir = project  
    utils_dir = project  
    tests_dir = project / "tests"
    reports_dir = project / "reports"
    reuse_index_path = project / "reuse_index.json"
    workflow_path = workflow_root / f"{suffix}.workflow.json"
    unresolved_report_path = reports_dir / f"unresolved_report_{suffix}.json"
    coverage_report_path = reports_dir / f"coverage_audit_{suffix}.json"

    # Ensure output folders exist
    for d in [pom_root, pages_dir, workflows_dir, specs_dir, features_dir, steps_dir,
              ui_components_dir, utils_dir, tests_dir, reports_dir]:
        d.mkdir(parents=True, exist_ok=True)

    # Build step commands
    steps: List[Dict[str, Any]] = []

    # 0) generate_ts_tc_enriched (NEW - moved from Assert to Generate)
    steps.append(dict(
        name="generate_ts_tc_enriched",
        cmd=[py, "-m", "src.generate_ts_tc_enriched",
             "--project", str(project),
             "--input", str(tstc_initial),
             "--locator", str(slim_locator),
             "--out", str(tstc_enriched),
             "--no-filter",
             "--llm", llm]
    ))

    # # 1) generate_ui_components
    # steps.append(dict(
    #     name="generate_ui_components",
    #     cmd=[py, "-m", "src.generate_ui_components",
    #          "--project", str(project),
    #          "--registry", str(registry),
    #          "--out-dir", str(ui_components_dir)]
    # ))

    # 1) generate_utils
    #steps.append(dict(
    #    name="generate_utils",
    #   cmd=[py, "-m", "src.generate_utils",
    #         "--project", str(project),
    #         "--registry", str(registry),
    #         "--out-dir", str(utils_dir)]
    #))

    # 2) workflow_from_tstc (NEW)
    from .rawlog_reader import resolve_raw_log_path
    raw_log_path = resolve_raw_log_path(project / "raw_logs" / f"app_json_{suffix}.json")
    steps.append(dict(
        name="workflow_from_tstc",
        cmd=[py, "-m", "src.workflow_from_tstc",
             "--project", str(project),
             "--scenario-suffix", suffix,
             "--input", str(tstc_enriched),
             "--locator", str(slim_locator),
             "--workflow-dir", str(workflow_root),
             "--raw-log", str(raw_log_path)]
    ))

    # Close raw-log/workflow gaps before downstream code generation.  The
    # auditor derives all identifiers from the supplied log and workflow, so
    # this is application-agnostic and idempotent.
    if raw_log_path.exists() and args.synthesize_missing_coverage:
        steps.append(dict(
            name="coverage_audit_synthesis",
            cmd=[py, "-m", "src.coverage_auditor",
                 "--raw-log", str(raw_log_path),
                 "--workflow", str(workflow_path),
                 "--report", str(coverage_report_path),
                 "--locator", str(slim_locator),
                 "--synthesize-missing"]
        ))

    # 3) pom_from_workflow (NEW)
    steps.append(dict(
        name="pom_from_workflow",
        cmd=[py, "-m", "src.pom_from_workflow",
             "--project", str(project),
             "--scenario-suffix", suffix,
    #         "--input", str(workflow_path),
    #         "--pages-dir", str(pages_dir),
    #         "--workflows-dir", str(workflows_dir),
    #         "--llm", llm
             ] 
 #           + ts_flag
    ))

    # 4) specs_from_pom (NEW)
    steps.append(dict(
        name="specs_from_pom",
        cmd=[py, "-m", "src.specs_from_pom",
             "--project", str(project),
             "--scenario-suffix", suffix,
             "--input", str(workflow_path),
             "--out-dir", str(specs_dir),
             "--llm", llm] 
#             + ts_flag
    ))

    # 5) gherkin_from_workflow (generates Gherkin directly from workflow JSON)
    steps.append(dict(
        name="gherkin_from_workflow",
        cmd=[py, "-m", "src.gherkin_from_workflow",
             "--project", str(project),
             "--scenario-suffix", suffix,
             "--out", str(features_dir / f"tstc_enriched_{suffix}.feature")] + inline_testdata_flag
    ))

    # 5.1) testdata_binder  (with raw log extraction)
    steps.append(dict(
        name="testdata_binder",
        cmd=[py, "-m", "src.testdata_binder",
            "--project", str(project),
            "--scenario-suffix", suffix,
            "--raw-logs-dir", str(project / "raw_logs")]
    ))

    # 5.2) feature_examples_backfill  (patch Examples tables with testdata JSONs)
    steps.append(dict(
        name="feature_examples_backfill",
        cmd=[py, "-m", "src.feature_examples_backfill",
            "--feature", str(features_dir / f"tstc_enriched_{suffix}.feature"),
            "--testdata-dir", str(project / "testdata"),
            "--scenario-suffix", suffix]
    ))

    # 6) steps_from_gherkin  (NEW, after testdata_binder)
    # steps.append(dict(
    #    name="steps_from_gherkin",
    #    cmd=[py, "-m", "src.steps_from_gherkin",
    #        "--project", str(project),
    #        "--scenario-suffix", suffix,
  #           "--features", str(features_dir / tstc_enriched_f"{suffix}.feature"),
  #          "--workflow", str(workflow_root / f"{suffix}.workflow.json"),
  #          "--out-dir", str(steps_dir),
  #          "--llm", llm] + (["--ts"] if args.ts else [])
#  ))

    # 7) reuse_index
    steps.append(dict(
        name="reuse_index",
        cmd=[py, "-m", "src.reuse_index",
 #            "--project", str(project),
             "--workflow-dir", str(workflows_dir),   
             "--registry", str(registry),
             "--locator", str(slim_locator),
 #            "--pages-dir", str(pages_dir),
 #            "--steps-dir", str(steps_dir),
 #            "--utils-dir", str(utils_dir),
 #            "--ui-components-dir", str(ui_components_dir),
             "--out", str(reuse_index_path),
             "--debug"]
             + (["--ts"] if args.ts else [])
    ))

    # 8) reuse_rewriter
    # steps.append(dict(
    #    name="reuse_rewriter",
    #    cmd=[py, "-m", "src.reuse_rewriter",
    #         "--workflow-dir", str(workflows_dir),
     #        "--project", str(project),
     #        "--registry", str(registry),
     #       "--locator", str(slim_locator),
    #         "--reuse-index", str(reuse_index_path),
    #         "--poms", str(pom_root),
    #         "--stepdefs", str(steps_dir),
     #        "--utils", str(utils_dir),
     #        "--ui-components-dir", str(ui_components_dir)]
     #        "--debug"] + (["--ts"] if args.ts else [])
    # ))

    # 9) generate_component_registry
    #steps.append(dict(
    #    name="generate_component_registry",
    #    cmd=[py, "-m", "src.generate_component_registry",
    #          "--project", str(project),
    #          "--input-dir", str(project),
      #       "--features-dir", str(features_dir),
      #       "--steps-dir", str(steps_dir),
      #       "--pages-dir", str(pages_dir),
       #      "--utils-dir", str(utils_dir),
      #       "--ui-components-dir", str(ui_components_dir),
    #         "--input", str(nav_locator),
    #         "--registry", str(registry)]
    #))

    # 10) cucumber_config_from_registry
    #steps.append(dict(
    #    name="generate_runtime_support",
    #    cmd=[py, "-m", "src.generate_runtime_support",
    #         "--project", str(project)]
    #))

    if args.dry_run:
        for s in steps:
            print(f"\n[DRY-RUN Generate:{s['name']}]")
            print("  " + " ".join(s["cmd"]))
        print(f"\n[DRY-RUN Generate:unresolved_report]")
        print(f"  Generate unresolved report: {unresolved_report_path}")
        if raw_log_path.exists():
            print(f"[DRY-RUN Generate:coverage_audit]")
            print(f"  Generate coverage report: {coverage_report_path}")
        print("\n✅ DRY RUN complete.")
        return

    # Execute steps in order, fail-fast
    for s in steps:
        run_step(s["name"], s["cmd"], cwd=REPO_ROOT)

    # Final, strict audit is intentionally after all workflow-producing work.
    # No report is fabricated when a project has no Learn raw log.
    if raw_log_path.exists():
        print("\n[Generate:coverage_audit]")
        coverage_cmd = [py, "-m", "src.coverage_auditor",
                        "--raw-log", str(raw_log_path),
                        "--workflow", str(workflow_path),
                        "--report", str(coverage_report_path)]
        # Only enforce 100% fail-below if explicit or if synthesis was performed
        if not args.allow_coverage_gaps and args.synthesize_missing_coverage:
            coverage_cmd += ["--fail-below", "100"]
        elif os.getenv("QE_MIN_COVERAGE_RATE"):
            coverage_cmd += ["--fail-below", os.getenv("QE_MIN_COVERAGE_RATE")]
        run_step("coverage_audit", coverage_cmd, cwd=REPO_ROOT)

    # Generate unresolved report after workflow_from_tstc has run
    print("\n[Generate:unresolved_report]")
    unresolved_count = _generate_unresolved_report(
        workflow_path, 
        unresolved_report_path,
        project_path=project,
        suffix=suffix
    )
    
    # Check unresolved thresholds
    if unresolved_count > 0:
        print(f"⚠️  Found {unresolved_count} unresolved step(s)")
        
        if args.fail_on_unresolved:
            raise RuntimeError(
                f"Pipeline failed: {unresolved_count} unresolved steps found. "
                f"Re-run Learn phase to capture missing UI elements, then regenerate."
            )
        
        # Check threshold
        if workflow_path.exists():
            with open(workflow_path, "r", encoding="utf-8") as f:
                wf = json.load(f)
            total_steps = sum(
                len(sc.get("steps", [])) 
                for sc in wf.get("scenarios", []) 
                if isinstance(sc, dict)
            )
            if total_steps > 0:
                unresolved_pct = unresolved_count / total_steps
                if unresolved_pct > args.unresolved_threshold:
                    raise RuntimeError(
                        f"Pipeline failed: Unresolved percentage ({unresolved_pct:.1%}) exceeds "
                        f"threshold ({args.unresolved_threshold:.1%}). "
                        f"Re-run Learn phase to capture missing UI elements."
                    )

    print("\n✅ Generate pipeline (workflow version) completed successfully.")


if __name__ == "__main__":
    main()
