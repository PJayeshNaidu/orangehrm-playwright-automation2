"""
Merge scenario business_rules_<suffix>.md into global/global business_rules_Global.md with de-duplication.
Writes a per-scenario merge summary under global/merge_summary_<suffix>.md (appended section).

Usage:
  python -m src.merge_business_rules --project banking_app --scenario-suffix SingleFund
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import List


def _read_lines(p: Path) -> List[str]:
    if not p.exists():
        return []
    return [ln.rstrip("\n") for ln in p.read_text(encoding="utf-8").splitlines()]


def main():
    ap = argparse.ArgumentParser(description="Merge scenario business rules into global store")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--in", dest="in_path", required=False)
    ap.add_argument("--out", dest="out_path", required=False)
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    br_dir = project / "functional" / "business_rules"
    if args.in_path:
        in_path = Path(args.in_path)
    else:
        md = br_dir / f"business_rules_{suffix}.md"
        txt = br_dir / f"business_rules_{suffix}.txt"
        in_path = md if md.exists() else txt

    global_dir = project / "global"
    if args.out_path:
        out_path = Path(args.out_path)
        existing_global = out_path
    else:
        out_path = global_dir / "business_rules_Global.md"
        existing_global = out_path

    summary_path = project / "global" / f"merge_summary_{suffix}.md"
    summary_path.parent.mkdir(parents=True, exist_ok=True)

    scenario_lines = _read_lines(in_path)
    global_lines = _read_lines(existing_global)

    seen = set(ln.strip() for ln in global_lines if ln.strip())
    added = []
    for ln in scenario_lines:
        key = ln.strip()
        if not key:
            continue
        if key not in seen:
            added.append(ln)
            seen.add(key)

    if added:
        with out_path.open("a", encoding="utf-8") as f:
            if global_lines and global_lines[-1].strip():
                f.write("\n")
            f.write("\n".join(added) + "\n")

    # Write summary section (append)
    section = [
        f"## Business Rules Merge: {suffix}",
        f"Input: {in_path}",
        f"Global: {out_path}",
        f"Added lines: {len(added)}",
        "",
    ]
    with summary_path.open("a", encoding="utf-8") as f:
        f.write("\n".join(section))

    print(f"Merged business rules. Added: {len(added)} -> {out_path}\nSummary updated: {summary_path}")


if __name__ == "__main__":
    main()

