"""
Merge scenario roles_<suffix>.md into global/global roles_Global.md.
- Attempts simple role-aware merge: collects permissions under each role heading and unions them
- Falls back to line de-duplication for free-form text

Usage:
  python -m src.merge_roles --project banking_app --scenario-suffix SingleFund
"""
from __future__ import annotations

import argparse, re
from pathlib import Path
from typing import Dict, List, Tuple

ROLE_HEADER_RE = re.compile(r"^(?:\d+\.)?\s*([A-Za-z][A-Za-z0-9 _-]+)\s*:?\s*$")
BULLET_RE = re.compile(r"^\s*(?:-|\*)\s+(.*\S)\s*$")


def _parse_roles(lines: List[str]) -> Dict[str, List[str]]:
    roles: Dict[str, List[str]] = {}
    current: str | None = None
    for ln in lines:
        b = BULLET_RE.match(ln)
        if b and current:
            perm = b.group(1).strip()
            if perm and perm not in roles[current]:
                roles[current].append(perm)
            continue
        m = ROLE_HEADER_RE.match(ln)
        if m:
            current = m.group(1).strip()
            roles.setdefault(current, [])
    return roles


def _read_lines(p: Path) -> List[str]:
    if not p.exists():
        return []
    return [ln.rstrip("\n") for ln in p.read_text(encoding="utf-8").splitlines()]


def _merge_roles(global_roles: Dict[str, List[str]], new_roles: Dict[str, List[str]]) -> Tuple[Dict[str, List[str]], int]:
    added = 0
    for role, perms in new_roles.items():
        dst = global_roles.setdefault(role, [])
        for perm in perms:
            if perm not in dst:
                dst.append(perm)
                added += 1
    return global_roles, added


def _render_roles(roles: Dict[str, List[str]]) -> List[str]:
    out: List[str] = []
    for role in sorted(roles.keys()):
        perms = roles[role]
        if not perms:
            continue
        out.append(f"{role}:")
        for p in sorted(perms):
            out.append(f"- {p}")
        out.append("")
    # drop trailing blank
    while out and not out[-1].strip():
        out.pop()
    return out


def main():
    ap = argparse.ArgumentParser(description="Merge scenario roles into global roles file")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--in", dest="in_path", required=False)
    ap.add_argument("--out", dest="out_path", required=False)
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    roles_dir = project / "functional" / "roles"
    if args.in_path:
        in_path = Path(args.in_path)
    else:
        md = roles_dir / f"roles_{suffix}.md"
        txt = roles_dir / f"roles_{suffix}.txt"
        in_path = md if md.exists() else txt

    global_dir = project / "global"
    if args.out_path:
        out_path = Path(args.out_path)
        existing_global = out_path
    else:
        out_path = global_dir / "roles_Global.md"
        existing_global = out_path

    summary_path = project / "global" / f"merge_summary_{suffix}.md"
    summary_path.parent.mkdir(parents=True, exist_ok=True)

    scenario_lines = _read_lines(in_path)
    global_lines = _read_lines(existing_global)

    # Parse to role->permissions
    new_roles = _parse_roles(scenario_lines)
    if not new_roles:
        # fallback to line de-dup
        new_roles = {"Global": [ln for ln in scenario_lines if ln.strip()]}
    global_roles = _parse_roles(global_lines)
    if not global_roles and global_lines:
        global_roles = {"Global": [ln for ln in global_lines if ln.strip()]}

    merged_roles, added_count = _merge_roles(global_roles, new_roles)

    # Write merged
    out_lines = _render_roles(merged_roles)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")

    # Append summary
    section = [
        f"## Roles Merge: {suffix}",
        f"Input: {in_path}",
        f"Global: {out_path}",
        f"Added permissions: {added_count}",
        "",
    ]
    with summary_path.open("a", encoding="utf-8") as f:
        f.write("\n".join(section))

    print(f"Merged roles. Added permissions: {added_count} -> {out_path}\nSummary updated: {summary_path}")


if __name__ == "__main__":
    main()

