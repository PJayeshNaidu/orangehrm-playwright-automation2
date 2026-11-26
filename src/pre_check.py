"""
pre_check.py

Validate that all aliases referenced in Gherkin feature files exist in a given
locator JSON (slim or full). Useful to decide whether slim_locator.json is
sufficient or you should fall back to navigation_locator.json.

Exit codes:
  0 = OK (no missing aliases)
  2 = Missing aliases found
  3 = Invalid locator schema
  4 = Features path not found / no .feature files
"""
from __future__ import annotations

import argparse, json, os, re, sys
from pathlib import Path
from typing import Iterable, Set, Tuple
from typing import Optional

# Project-relative path resolution: only prefix paths under input/, artifacts/, or out/

def _resolve_project_path(project: Optional[str], p: Optional[str]) -> Optional[str]:
    if not project or not p:
        return p
    try:
        pp = Path(p)
        if pp.is_absolute():
            return p
    except Exception:
        return p
    ps = str(p).replace("\\", "/").lstrip("./")
    if ps in ("input", "artifacts", "out") or ps.startswith(("input/", "artifacts/", "out/")):
        return str(Path(project) / p)
    return p


try:
    # Prefer repo's validator if available
    from .locator_utils import validate_locator  # type: ignore
except Exception:
    def validate_locator(obj):  # fallback: minimal structural check
        ok = isinstance(obj, dict) and isinstance(obj.get("pages"), dict)
        return (ok, [] if ok else ["locator JSON must be an object with a 'pages' dict"])  # type: ignore


STEP_ALIAS_RE = re.compile(r"\"([A-Za-z0-9_]+)\"\s*$")


def _feature_files(path: Path) -> Iterable[Path]:
    if path.is_file() and path.suffix.lower() == ".feature":
        yield path
        return
    if path.is_dir():
        for f in path.rglob("*.feature"):
            yield f
        return


def _aliases_in_features(path: Path) -> Set[str]:
    aliases: Set[str] = set()
    files = list(_feature_files(path))
    for fp in files:
        try:
            text = fp.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for line in text.splitlines():
            m = STEP_ALIAS_RE.search(line.strip())
            if m:
                aliases.add(m.group(1))
    return aliases


def _aliases_in_locator(locator_obj: dict) -> Set[str]:
    present: Set[str] = set()
    for page in (locator_obj.get("pages") or {}).values():
        ctrls = (page or {}).get("controls") or {}
        for alias in ctrls.keys():
            present.add(alias)
    return present


def check(features_path: str, locator_path: str) -> Tuple[Set[str], Set[str]]:
    """Return (missing, extras) in relation to locator.

    missing = aliases used in features but not present in locator
    extras  = aliases present in locator but not used in features (informational)
    """
    features_p = Path(features_path)
    if not features_p.exists():
        print(f"❌ Features path not found: {features_path}")
        sys.exit(4)

    used = _aliases_in_features(features_p)

    try:
        loc = json.loads(Path(locator_path).read_text(encoding="utf-8"))
    except Exception as e:
        print(f"❌ Failed to read locator JSON: {locator_path}: {e}")
        sys.exit(3)

    ok, errors = validate_locator(loc)
    if not ok:
        print("❌ Locator failed schema validation:")
        for e in errors:
            print(f"   - {e}")
        sys.exit(3)

    present = _aliases_in_locator(loc)
    missing = used - present
    extras = present - used
    return missing, extras


def main():
    ap = argparse.ArgumentParser(description="Pre-check that feature aliases exist in locator JSON (slim or full)")
    ap.add_argument("--features", required=True, help="Path to a feature file or directory containing .feature files")
    ap.add_argument("--locator", required=True, help="Path to locator JSON (slim_locator.json or navigation_locator.json)")
    ap.add_argument("--json-report", required=False, help="Optional path to write a JSON report")
    ap.add_argument("--no-fail", action="store_true", help="Do not exit non-zero on missing aliases; just warn")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    features_p = _resolve_project_path(project, args.features)
    locator_p = _resolve_project_path(project, args.locator)
    json_report_p = _resolve_project_path(project, args.json_report)

    missing, extras = check(features_p, locator_p)

    print("\nPre-check summary:")
    print(f"  Features: {features_p}")
    print(f"  Locator:  {locator_p}")
    print(f"  Missing aliases: {len(missing)}")
    if missing:
        for a in sorted(missing):
            print(f"    - {a}")
    print(f"  Extra aliases in locator (unused): {len(extras)}")
    if extras:
        # only informational; can be helpful to prune slim sets
        print("    (informational)")

    if json_report_p:
        report = {
            "features": features_p,
            "locator": locator_p,
            "missing_aliases": sorted(missing),
            "extra_aliases": sorted(extras),
            "ok": len(missing) == 0,
        }
        Path(json_report_p).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"  Report written: {json_report_p}")

    if missing and not args.no_fail:
        sys.exit(2)


if __name__ == "__main__":
    main()

