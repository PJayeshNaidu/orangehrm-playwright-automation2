"""
create_scenario_notes.py — Create or overwrite a scenario notes file.

Creates:  <project>/functional/scenarios/scenario_<suffix>.txt

Usage (CLI):
    python create_scenario_notes.py --project banking_app --scenario-suffix login --notes "User logs into the application"

If --notes is omitted the script reads from stdin so it can accept
multi-line notes when piped or redirected.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def create_scenario_notes(project: str, suffix: str, notes: str) -> Path:
    """
    Write notes to <project>/functional/scenarios/scenario_<suffix>.txt.
    Creates parent directories if they do not exist.
    Returns the path written.
    """
    out_dir = Path(project) / "functional" / "scenarios"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"scenario_{suffix}.txt"
    out_path.write_text(notes.strip(), encoding="utf-8")
    return out_path


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Create a scenario notes file at <project>/functional/scenarios/scenario_<suffix>.txt"
    )
    ap.add_argument("--project", required=True, help="Project directory name (e.g. banking_app)")
    ap.add_argument("--scenario-suffix", required=True, help="Scenario suffix (e.g. login, TransferFunds)")
    ap.add_argument(
        "--notes",
        required=False,
        default=None,
        help="Scenario notes text. If omitted, reads from stdin.",
    )
    ap.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing file without prompting.",
    )
    args = ap.parse_args()

    notes = args.notes
    if notes is None:
        print("Enter scenario notes (press Ctrl+Z then Enter on Windows, or Ctrl+D on Unix, when done):")
        notes = sys.stdin.read()

    notes = notes.strip()
    if not notes:
        print("ERROR: Notes cannot be empty.", file=sys.stderr)
        sys.exit(1)

    # Check for existing file
    existing = Path(args.project) / "functional" / "scenarios" / f"scenario_{args.scenario_suffix}.txt"
    if existing.exists() and not args.force:
        print(f"WARNING: File already exists: {existing}")
        answer = input("Overwrite? [y/N]: ").strip().lower()
        if answer not in ("y", "yes"):
            print("Aborted.")
            sys.exit(0)

    out_path = create_scenario_notes(args.project, args.scenario_suffix, notes)
    print(f"✅ Scenario notes written to: {out_path}")


if __name__ == "__main__":
    main()
