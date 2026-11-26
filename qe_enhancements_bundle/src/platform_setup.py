from __future__ import annotations

"""Bootstrap per-program folder layout for the QE Scripts Generator platform.

Given a project/program name, this script creates the standard folder structure
expected by the Learn → Inspect → Model → Assert → Generate → Evolve pipeline.

Usage (from repo root):
  python -m src.platform_setup --project banking_app

The command is idempotent: existing folders are left as-is.
"""

import argparse
import shutil
from pathlib import Path
from typing import Iterable, List


# Directories that should exist under each <project> root
_REQUIRED_SUBDIRS: tuple[str, ...] = (
    "functional",
    "functional/scenarios",
    "functional/business_rules",
    "functional/roles",
    "functional/app_flows",
    "raw_logs",
    "config",
    "locators",
    "tstc",
    "global",
    "features",
    "specs",
    "workflows",
    "pom",
    "pom/pages",
    "pom/workflows",
    "tests",
    "testdata",
    "execution_plans",
    "execution_plans/config",
    "src",
    "src/features",
    "src/pom",
    "src/pom/pages",
    "src/pom/workflows",
    "src/specs",
    "src/steps",
    "src/steps/support",
)


def _ensure_dirs(project_root: Path, rel_paths: Iterable[str]) -> List[Path]:
    """Create required subdirectories under project_root.

    Returns the list of directories that were newly created.
    """

    created: List[Path] = []
    for rel in rel_paths:
        d = project_root / rel
        if not d.exists():
            d.mkdir(parents=True, exist_ok=True)
            created.append(d)
    return created


def _copy_files(project_root: Path) -> List[tuple[Path, Path]]:
    """Copy setup files to their respective locations in the project."""
    repo_root = Path(__file__).resolve().parent.parent

    files_to_copy = [
        ("engine/core/hooks.ts", "src/steps/support/hooks.ts"),
        ("engine/core/world.ts", "src/steps/support/world.ts"),
        ("engine/core/generic.steps.ts", "src/steps/generic.steps.ts"),
        ("engine/core/Pages.ts", "src/pom/pages/Pages.ts"),
        ("engine/core/BasePage.ts", "src/pom/pages/BasePage.ts"),
        ("engine/config/playwright.config.ts", "playwright.config.ts"),
        ("engine/config/cucumber.js", "cucumber.js"),
    ]

    copied = []
    for src_rel, dst_rel in files_to_copy:
        src = repo_root / src_rel
        dst = project_root / dst_rel
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)
            copied.append((src, dst))

    return copied
def run(project: str) -> None:
    """Ensure the standard folder structure exists for <project>.

    The project may be passed as a relative or absolute path. If it does not
    yet exist, it will be created.
    """

    project_root = Path(project).resolve()
    project_root.mkdir(parents=True, exist_ok=True)

    created = _ensure_dirs(project_root, _REQUIRED_SUBDIRS)
    copied = _copy_files(project_root)

    print(f"\n[platform_setup] Project root: {project_root}")
    if created or copied:
        if created:
            print("Created directories:")
            for d in created:
                print(f"  - {d}")
        if copied:
            print("Copied files:")
            for src, dst in copied:
                print(f"  - {src.name} -> {dst}")
    else:
        print("All required directories and files already exist; nothing to do.")


def main(argv: List[str] | None = None) -> None:
    ap = argparse.ArgumentParser(
        description=(
            "Create the standard per-program folder layout required by "
            "Learn/Inspect/Model/Assert/Generate/Evolve."
        )
    )
    ap.add_argument(
        "--project",
        required=True,
        help=(
            "Project root directory (e.g., banking_app). Can be a relative "
            "or absolute path."
        ),
    )
    args = ap.parse_args(argv)

    run(args.project)


if __name__ == "__main__":  # pragma: no cover - CLI entry
    main()

