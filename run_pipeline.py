import argparse
import os
import shutil
import sys
from pathlib import Path
from typing import List, Optional


MODES = [
    (1, "Inspect"),
    (2, "Model"),
    (3, "Assert"),
    (4, "Generate")
]


def _build_cmd(
    project: str,
    scenario: str,
    mode_name: str,
    llm: Optional[str],
    llm_config: Optional[str],
    mcp_url: Optional[str],
    ts: bool,
    inspect_method: Optional[str],
    split_testdata: bool,
    include_data: bool,
) -> List[str]:
    """
    Build a python -m src.e2e_orchestrator command for the given mode.
    For Generate mode, use e2e_workflow_orchestrator instead.
    We always pass --project, --scenario-suffix, and --mode.
    We pass --llm to all LLM-using modes (Inspect, Model, Assert, Generate).
    We pass --mcp-url to Assert only if provided.
    We pass --ts to Generate when requested.
    """
    # Generate mode uses e2e_workflow_orchestrator
    if mode_name == "Generate":
        cmd = [sys.executable, "-m", "src.e2e_workflow_orchestrator", "--project", project, "--scenario-suffix", scenario]
        if llm:
            cmd += ["--llm", llm]
        if ts:
            cmd += ["--ts"]
        if not split_testdata:
            cmd += ["--inline-testdata"]
        return cmd
    
    cmd = [sys.executable, "-m", "src.e2e_orchestrator", "--mode", mode_name, "--project", project, "--scenario-suffix", scenario]

    if mode_name in {"Inspect", "Model", "Assert"}:
        if llm:
            cmd += ["--llm", llm]
        if llm_config:
            cmd += ["--llm-config", llm_config]

    if mode_name == "Inspect" and inspect_method:
        cmd += ["--inspect-method", inspect_method]

    if mode_name == "Assert" and mcp_url:
        cmd += ["--mcp-url", mcp_url]
        if include_data:
            cmd += ["--include-data"]

    if mode_name == "Generate" and ts:
        cmd += ["--ts"]

    return cmd


def run_step(
    mode_index: int,
    mode_name: str,
    project: str,
    scenario: str,
    llm: Optional[str],
    llm_config: Optional[str],
    mcp_url: Optional[str],
    ts: bool,
    inspect_method: Optional[str],
    split_testdata: bool,
    include_data: bool,
) -> int:
    cmd = _build_cmd(project, scenario, mode_name, llm, llm_config, mcp_url, ts, inspect_method, split_testdata, include_data)
    """
    Run a single pipeline step by importing the module and calling main() directly.
    This avoids subprocess.run([sys.executable, ...]) which breaks inside a Nuitka exe
    because sys.executable does not point to a real python.exe in the dist folder.
    """
    print(f"[{mode_name}] Project={project} Scenario={scenario}")

    # Build the args list (same logic as _build_cmd but skip the executable prefix)
    if mode_name == "Generate":
        import src.e2e_workflow_orchestrator as _mod
        args = ["--project", project, "--scenario-suffix", scenario]
        if llm:
            args += ["--llm", llm]
        if ts:
            args += ["--ts"]
        if not split_testdata:
            args += ["--inline-testdata"]
    else:
        import src.e2e_orchestrator as _mod
        args = ["--mode", mode_name, "--project", project, "--scenario-suffix", scenario]
        if mode_name in {"Inspect", "Model", "Assert"}:
            if llm:
                args += ["--llm", llm]
            if llm_config:
                args += ["--llm-config", llm_config]
        if mode_name == "Inspect" and inspect_method:
            args += ["--inspect-method", inspect_method]
        if mode_name == "Assert" and mcp_url:
            args += ["--mcp-url", mcp_url]

    print("    args:", " ".join(args))

    old_argv = sys.argv[:]
    sys.argv = ["run_pipeline"] + args
    try:
        _mod.main()
        return 0
    except SystemExit as exc:
        code = exc.code if exc.code is not None else 0
        return int(code) if str(code).isdigit() else (1 if code else 0)
    except Exception as exc:
        import traceback
        print(f"[ERROR] {mode_name} raised an exception: {exc}", file=sys.stderr)
        traceback.print_exc()
        return 1
    finally:
        sys.argv = old_argv


def sync_generated_to_src(project: str, scenario: str) -> None:
    """Copy newly generated artefacts from project root folders into src/.

    Only files that do not already exist in the destination are copied.
    Existing files are left untouched so repeated runs are safe.

    Mappings:
      <project>/pom/pages/<page>.ts         -> <project>/src/pom/pages/<page>.ts
      <project>/pom/workflows/*Workflow.ts  -> <project>/src/pom/workflows/*Workflow.ts
      <project>/specs/<scenario>.spec.ts    -> <project>/src/specs/<scenario>.spec.ts
      <project>/testdata/**                 -> <project>/src/testdata/**  (new files only)
    """
    project_root = Path(project).resolve()
    copied: list[tuple[Path, Path]] = []
    skipped: list[Path] = []

    def _copy_if_new(src: Path, dst: Path, force: bool = False) -> None:
        if dst.exists() and not force:
            skipped.append(dst)
        else:
            shutil.copy2(src, dst)
            copied.append((src, dst))

    # --- pom/pages ---
    src_pom_pages = project_root / "src" / "pom" / "pages"
    src_pom_pages.mkdir(parents=True, exist_ok=True)
    for ts_file in (project_root / "pom" / "pages").glob("*.ts"):
        # Pages.ts is a dynamically generated registry and must always overwrite the initial placeholder
        force = (ts_file.name == "Pages.ts")
        _copy_if_new(ts_file, src_pom_pages / ts_file.name, force=force)

    # --- pom/workflows ---
    src_pom_wf = project_root / "src" / "pom" / "workflows"
    src_pom_wf.mkdir(parents=True, exist_ok=True)
    for ts_file in (project_root / "pom" / "workflows").glob("*Workflow.ts"):
        _copy_if_new(ts_file, src_pom_wf / ts_file.name)

    # --- specs ---
    src_specs = project_root / "src" / "specs"
    src_specs.mkdir(parents=True, exist_ok=True)
    spec_file = project_root / "specs" / f"{scenario}.spec.ts"
    if spec_file.exists():
        _copy_if_new(spec_file, src_specs / spec_file.name)

    # --- testdata (file-by-file, new files only) ---
    src_testdata_root = project_root / "testdata"
    dst_testdata_root = project_root / "src" / "testdata"
    if src_testdata_root.exists():
        dst_testdata_root.mkdir(parents=True, exist_ok=True)
        for src_file in src_testdata_root.rglob("*"):
            if src_file.is_file():
                rel = src_file.relative_to(src_testdata_root)
                dst_file = dst_testdata_root / rel
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                _copy_if_new(src_file, dst_file)

    # --- Report ---
    print()
    if copied:
        print("[sync_to_src] Newly copied artefacts to src/:")
        for src, dst in copied:
            print(f"  + {src.relative_to(project_root)} -> {dst.relative_to(project_root)}")
    if skipped:
        print(f"[sync_to_src] Skipped {len(skipped)} already-existing file(s) (use --force-sync to overwrite).")
    if not copied and not skipped:
        print("[sync_to_src] No generated artefacts found to sync.")


def main():
    parser = argparse.ArgumentParser(description="Run the E2E pipeline for a given scenario.")
    parser.add_argument("--project", default="mss_banking_app", help="Project name (default: mss_banking_app)")
    parser.add_argument("--scenario", required=True, help="Scenario suffix (required)")
    parser.add_argument("--start", type=int, default=1, help="Start step index (1-4, default: 1)")
    parser.add_argument("--end", type=int, default=4, help="End step index (1-4, default: 4)")
    parser.add_argument("--llm", default="openrouter", help="LLM provider identifier or config hint (default: openrouter)")
    parser.add_argument("--llm-config", default="", help="Path to llm_config.json (default: config/llm_config.json)")
    parser.add_argument("--mcp-url", default="", help="MCP server URL for Assert mode (default: disabled; set explicitly to enable MCP)")
    parser.add_argument("--ts", action="store_true", help="Generate TypeScript page objects/specs in Generate mode (optional flag)")
    parser.add_argument("--inline-testdata", action="store_true", help="Use inline actual values in Gherkin Examples table instead of external testdata JSON lookup (default: external testdata)")
    parser.add_argument("--inspect-method", choices=["original", "updated"], default="original",
                        help="Inspect phase implementation to use: 'original' or 'updated' modules.")
    parser.add_argument("--include-data", action="store_true", help="Include data files in the generated artefacts.")

    args = parser.parse_args()

    if not (1 <= args.start <= 4 and 1 <= args.end <= 4):
        print("Error: --start and --end must be between 1 and 4")
        sys.exit(2)

    if args.start > args.end:
        print("Error: --start must be <= --end")
        sys.exit(2)

    rc = 0
    for idx, name in MODES:
        if args.start <= idx <= args.end:
            rc = run_step(
                idx,
                name,
                args.project,
                args.scenario,
                args.llm,
                args.llm_config,
                args.mcp_url,
                args.ts,
                args.inspect_method,
                not args.inline_testdata,
                args.include_data,
            )
            if rc != 0:
                print(f"[FAIL] {name} failed with exit code {rc}")
                sys.exit(rc)

    print("[OK] Pipeline completed successfully.")

    # Automatically sync generated artefacts into <project>/src/
    sync_generated_to_src(args.project, args.scenario)

    sys.exit(0)


if __name__ == "__main__":
    main()
