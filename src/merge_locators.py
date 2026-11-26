"""
Merge scenario-level navigation_locator_<suffix>.json into global navigation_locator.json.
- Default locations are resolved under --project following the standardized layout
- Writes a per-scenario merge summary under global/merge_summary_<suffix>.md

Usage:
  python -m src.merge_locators --project banking_app --scenario-suffix SingleFund [--force]
  # Optional explicit inputs/outputs:
  python -m src.merge_locators --project banking_app --scenario-suffix SingleFund \
      --in locators/navigation_locator_SingleFund.json \
      --out locators/navigation_locator.json
"""
from __future__ import annotations

import argparse, json
from pathlib import Path
from typing import Dict, Any, Tuple, List


def _load_json(p: Path) -> Dict[str, Any]:
    if not p.exists():
        return {"pages": {}}
    try:
        return json.loads(p.read_text(encoding="utf-8")) or {"pages": {}}
    except Exception:
        return {"pages": {}}


def _merge_locators(global_map: Dict[str, Any], new_map: Dict[str, Any], *, force: bool) -> Tuple[Dict[str, Any], List[str], List[str]]:
    """Return (merged, notes, conflicts)"""
    notes: List[str] = []
    conflicts: List[str] = []

    g_pages = global_map.setdefault("pages", {})
    n_pages = (new_map or {}).get("pages", {})

    for page_name, n_page in n_pages.items():
        if page_name not in g_pages:
            g_pages[page_name] = n_page
            notes.append(f"+ Added page: {page_name}")
            continue
        # merge controls
        g_controls = g_pages[page_name].setdefault("controls", {})
        n_controls = (n_page or {}).get("controls", {})
        for alias, n_ctrl in n_controls.items():
            if alias not in g_controls:
                g_controls[alias] = n_ctrl
                notes.append(f"  + Added control: {page_name}.{alias}")
            else:
                g_loc = (g_controls[alias] or {}).get("locator")
                n_loc = (n_ctrl or {}).get("locator")
                if g_loc == n_loc or n_loc in (None, ""):
                    # identical or new has no locator; keep global
                    continue
                if g_loc and n_loc and g_loc != n_loc:
                    conflicts.append(f"! Conflict: {page_name}.{alias} global='{g_loc}' new='{n_loc}'")
                    if force:
                        g_controls[alias]["locator"] = n_loc
                        notes.append(f"    ~ Overwrote locator for {page_name}.{alias} (force)")
                # also merge any fields new control may carry (non-destructive)
                for k, v in (n_ctrl or {}).items():
                    if k not in g_controls[alias]:
                        g_controls[alias][k] = v
    return global_map, notes, conflicts


def main():
    ap = argparse.ArgumentParser(description="Merge scenario navigation locator into global map")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--in", dest="in_path", required=False)
    ap.add_argument("--out", dest="out_path", required=False)
    ap.add_argument("--force", action="store_true", help="Overwrite conflicting locators with scenario version")
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    in_path = Path(args.in_path) if args.in_path else project / "locators" / f"navigation_locator_{suffix}.json"
    out_path = Path(args.out_path) if args.out_path else project / "locators" / "navigation_locator.json"
    summary_dir = project / "global"
    summary_dir.mkdir(parents=True, exist_ok=True)
    summary_path = summary_dir / f"merge_summary_{suffix}.md"

    new_map = _load_json(in_path)
    global_map = _load_json(out_path)

    merged, notes, conflicts = _merge_locators(global_map, new_map, force=args.force)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(merged, indent=2), encoding="utf-8")

    summary_lines = [
        f"# Locator Merge Summary: {suffix}",
        "",
        f"Input: {in_path}",
        f"Global: {out_path}",
        f"Force overwrite: {args.force}",
        "",
        "## Changes",
        *(notes or ["(None)"]),
        "",
        "## Conflicts",
        *(conflicts or ["(None)"]),
        "",
    ]
    summary_path.write_text("\n".join(summary_lines), encoding="utf-8")
    print(f"✅ Merged locators into {out_path}\n📝 Summary: {summary_path}")


if __name__ == "__main__":
    main()

