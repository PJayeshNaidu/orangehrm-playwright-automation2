"""
move_to_src.py
==============
Copies framework-generated files for a given scenario into the
<project>/src/ tree that the test runners pick up.

Usage
-----
    python move_to_src.py --scenario DevLogintoApp
    python move_to_src.py --scenario DevLogintoApp --project icn_demo --dry-run

Backup behaviour
----------------
If a file already exists in the destination, it is first copied to a ``bak/``
sub-folder (created automatically) with a timestamp appended to its name,
e.g. ``LoginPage_20260211_143000.ts``.  The original is then overwritten with
the newly generated version.
"""

import argparse
import filecmp
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from src.project_config import resolve_project

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent
ENGINE_CORE = ROOT / "engine" / "core"


def _engine_to_src_mapping(src: Path) -> List[Tuple[Path, Path]]:
    """
    Return a list of (engine_file, dest_file) pairs for framework files that
    live in ``engine/core/`` and must be kept in sync inside ``<project>/src/``.
    """
    return [
        (ENGINE_CORE / "BasePage.ts",      src / "pom" / "pages" / "BasePage.ts"),
        (ENGINE_CORE / "Pages.ts",         src / "pom" / "pages" / "Pages.ts"),
        (ENGINE_CORE / "generic.steps.ts", src / "steps" / "generic.steps.ts"),
        (ENGINE_CORE / "hooks.ts",         src / "steps" / "support" / "hooks.ts"),
        (ENGINE_CORE / "world.ts",         src / "steps" / "support" / "world.ts"),
    ]


def _sync_engine_to_src(
    src: Path, timestamp: str, dry_run: bool
) -> int:
    """
    Compare framework files in ``engine/core/`` with the copies in *src*.
    If a file is missing or differs, back up the old copy (when present) and
    overwrite it with the engine version.

    Returns the number of files updated.
    """
    mapping = _engine_to_src_mapping(src)
    updated = 0

    for engine_file, dest_file in mapping:
        if not engine_file.exists():
            print(f"  ⚠  Engine source missing, skipping: {engine_file.relative_to(ROOT)}")
            continue

        needs_copy = False
        reason = ""

        if not dest_file.exists():
            needs_copy = True
            reason = "MISSING"
        elif not filecmp.cmp(engine_file, dest_file, shallow=False):
            needs_copy = True
            reason = "CHANGED"

        if not needs_copy:
            print(f"  ✓  {dest_file.relative_to(ROOT)}  (up to date)")
            continue

        if dry_run:
            print(f"  [{reason}]  {engine_file.relative_to(ROOT)}  →  {dest_file.relative_to(ROOT)}")
            if dest_file.exists():
                bak_dir = dest_file.parent / "bak"
                bak_name = f"{dest_file.stem}_{timestamp}{dest_file.suffix}"
                print(f"             backup → {bak_dir.relative_to(ROOT)}/{bak_name}")
        else:
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            if dest_file.exists():
                bak_dir = dest_file.parent / "bak"
                bak_path = _backup(dest_file, bak_dir, timestamp)
                print(f"  [BACKUP]   {dest_file.name}  →  bak/{bak_path.name}")
            shutil.copy2(engine_file, dest_file)
            print(f"  [{reason}]  {engine_file.relative_to(ROOT)}  →  {dest_file.relative_to(ROOT)}")

        updated += 1

    return updated


def _backup(dest_file: Path, bak_dir: Path, timestamp: str) -> Path:
    """Copy *dest_file* into *bak_dir* with a timestamp suffix."""
    bak_dir.mkdir(parents=True, exist_ok=True)
    bak_name = f"{dest_file.stem}_{timestamp}{dest_file.suffix}"
    bak_path = bak_dir / bak_name
    shutil.copy2(dest_file, bak_path)
    return bak_path


def _move_files(
    label: str,
    src_dir: Path,
    dest_dir: Path,
    file_filter: Callable[[str], bool],
    timestamp: str,
    dry_run: bool,
) -> int:
    """
    Copy matching files from *src_dir* → *dest_dir*.

    Returns the number of files processed.
    """
    if not src_dir.exists():
        print(f"  ⚠  Source not found, skipping: {src_dir}")
        return 0

    files: List[Path] = sorted(
        f for f in src_dir.iterdir() if f.is_file() and file_filter(f.name)
    )

    if not files:
        print(f"  —  No matching files in {src_dir.relative_to(ROOT)}")
        return 0

    dest_dir.mkdir(parents=True, exist_ok=True)
    bak_dir = dest_dir / "bak"
    count = 0

    for src_file in files:
        dest_file = dest_dir / src_file.name
        exists = dest_file.exists()

        if dry_run:
            tag = "[OVERWRITE]" if exists else "[NEW]      "
            print(f"  {tag}  {src_file.relative_to(ROOT)}  →  {dest_file.relative_to(ROOT)}")
            if exists:
                bak_name = f"{dest_file.stem}_{timestamp}{dest_file.suffix}"
                print(f"             backup → {bak_dir.relative_to(ROOT)}/{bak_name}")
        else:
            if exists:
                bak_path = _backup(dest_file, bak_dir, timestamp)
                print(f"  [BACKUP]     {dest_file.name}  →  bak/{bak_path.name}")
            shutil.copy2(src_file, dest_file)
            action = "REPLACED" if exists else "COPIED  "
            print(f"  [{action}]  {src_file.name}  →  {dest_file.relative_to(ROOT)}")

        count += 1

    return count


# ---------------------------------------------------------------------------
# Mapping definitions
# ---------------------------------------------------------------------------

def _build_mappings(
    base: Path, src: Path, scenario: str
) -> List[Tuple[str, Path, Path, Callable[[str], bool]]]:
    """
    Return a list of (label, source_dir, dest_dir, filter_fn) tuples that
    describe which files to copy for the given scenario.
    """
    scenario_lower = scenario.lower()

    return [
        # Pages – copy ALL (shared across scenarios)
        (
            "Pages",
            base / "pom" / "pages",
            src / "pom" / "pages",
            lambda _f: True,
        ),
        # Workflows – match <Scenario>Workflow.*
        (
            "Workflows",
            base / "pom" / "workflows",
            src / "pom" / "workflows",
            lambda f, s=scenario: f.startswith(s),
        ),
        # Features – any file whose name contains the scenario
        (
            "Features",
            base / "features",
            src / "features",
            lambda f, s=scenario: s in f,
        ),
        # Test data – files starting with <Scenario>_
        (
            "Test data",
            base / "testdata",
            src / "testdata",
            lambda f, s=scenario: f.startswith(f"{s}_"),
        ),
        # Specs – case-insensitive match (generated names are lowercase)
        (
            "Specs",
            base / "specs",
            src / "specs",
            lambda f, sl=scenario_lower: sl in f.lower(),
        ),
    ]


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Move generated artefacts for a scenario into <project>/src/.",
    )
    parser.add_argument(
        "--scenario",
        required=True,
        help="Scenario name, e.g. DevLogintoApp  (case-sensitive for matching)",
    )
    parser.add_argument(
        "--project",
        default=None,
        help="Project folder name (default: read from config/runtime_config.json → project.name)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would happen without copying or backing-up any files",
    )

    args = parser.parse_args()

    # Resolve project name -------------------------------------------------
    project = resolve_project(args.project)

    base = ROOT / project
    src = base / "src"

    if not base.exists():
        print(f"Error: project directory does not exist: {base}")
        sys.exit(1)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    scenario = args.scenario

    print(f"{'[DRY RUN] ' if args.dry_run else ''}Moving artefacts for scenario: {scenario}")
    print(f"  Project : {project}")
    print(f"  From    : {base.relative_to(ROOT)}/")
    print(f"  To      : {src.relative_to(ROOT)}/")
    print()

    # --- Step 0: sync framework files from engine/core → src --------------
    print("── Engine framework sync ──")
    engine_updated = _sync_engine_to_src(src, timestamp, args.dry_run)
    if engine_updated:
        verb = "would be synced" if args.dry_run else "synced"
        print(f"  ↳ {engine_updated} framework file(s) {verb}.")
    else:
        print("  ↳ All framework files are already up to date.")
    print()

    total = 0
    mappings = _build_mappings(base, src, scenario)

    for label, source_dir, dest_dir, file_filter in mappings:
        print(f"── {label} ──")
        n = _move_files(label, source_dir, dest_dir, file_filter, timestamp, args.dry_run)
        total += n
        print()

    if total == 0:
        print("⚠  No files matched.  Double-check the --scenario value.")
    else:
        verb = "would be copied" if args.dry_run else "copied"
        print(f"✅  Done — {total} file(s) {verb}.")


if __name__ == "__main__":
    main()
