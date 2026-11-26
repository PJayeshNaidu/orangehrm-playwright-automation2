"""
Generate alias_mapping.json from Playwright codegen (app_flow.js).

Usage:
  python -m src.generate_alias_mapping --input app_flow.js --out config/alias_mapping.json
  python -m src.generate_alias_mapping --input app_flow.js --merge config/alias_mapping.json

Behavior:
- If --merge is NOT provided: writes a new mapping to --out (required)
- If --merge IS provided: creates a backup of the merge file and updates it in place
  (existing keys are preserved; new keys are added; existing keys are not overwritten)
"""
from __future__ import annotations

import re
import json
import argparse
import sys
from pathlib import Path
from datetime import datetime, timezone
from typing import Dict, Any, Optional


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


# ----------------------------- helpers ---------------------------------

def _titleize(s: str) -> str:
    s = (s or "").strip()
    # Replace separators with space, then TitleCase and remove spaces/underscores
    s = re.sub(r"[^A-Za-z0-9]+", " ", s)
    parts = [p for p in s.strip().split() if p]
    return "".join(p.capitalize() for p in parts)


def _alias_prefix(method: str, role: Optional[str]) -> str:
    role = (role or "").lower()
    method = (method or "").lower()
    if role == "link":
        return "lnk_"
    if role == "button":
        return "btn_"
    if role == "spinbutton":
        return "num_"
    # Input-ish methods default to text
    if method in ("getbylabel", "getbyplaceholder"):
        return "txt_"
    # Fallback
    return "ctrl_"


def _extract_from_css(selector: str) -> Optional[str]:
    # Try name attr
    m = re.search(r"name\s*=\s*['\"]([A-Za-z0-9_\-]+)['\"]", selector)
    if m:
        return m.group(1)
    # Try id attr or #id shortcut
    m = re.search(r"id\s*=\s*['\"]([A-Za-z0-9_\-]+)['\"]", selector)
    if m:
        return m.group(1)
    m = re.search(r"#([A-Za-z0-9_\-]+)", selector)
    if m:
        return m.group(1)
    # Try placeholder attr
    m = re.search(r"placeholder\s*=\s*['\"]([^'\"]+)['\"]", selector)
    if m:
        return m.group(1)
    return None


def _string_literal(expr: str) -> Optional[str]:
    # Extract first quoted string from an expression
    m = re.search(r"['\"]([^'\"]+)['\"]", expr)
    return m.group(1) if m else None


# ----------------------------- parsing ---------------------------------

def parse_app_flow(input_file: str) -> Dict[str, str]:
    """Parse raw logs (JS codegen or JSON events) and return a suggested mapping dict.

    Keys are lowercase keywords, values are suggested aliases like txt_Username, btn_Login.
    """
    suggestions: Dict[str, str] = {}
    from .rawlog_reader import resolve_raw_log_path
    path = resolve_raw_log_path(input_file)

    # JSON event log path (from unified recorder)
    if path.suffix.lower() == ".json":
        try:
            raw = path.read_text(encoding="utf-8")
            data = json.loads(raw)
        except Exception:
            data = []

        if isinstance(data, dict):
            events = data.get("events") or data.get("logs") or []
        elif isinstance(data, list):
            events = data
        else:
            events = []

        if isinstance(events, list):

            for ev in events:
                # Navigation-only link aliasing
                ev_type = (ev.get("type") or "").lower()
                if ev_type == "navigation":
                    url = ev.get("url") or ""
                    from urllib.parse import urlparse
                    path = urlparse(url).path
                    if path and path not in ("/", ""):
                        keyword = path.strip("/").lower()
                        alias_base = _titleize(keyword)
                        alias = f"lnk_{alias_base}"
                        if keyword not in suggestions:
                            suggestions[keyword] = alias
                    continue
                if not isinstance(ev, dict):
                    continue
                ev_type = (ev.get("type") or "").lower()
                if ev_type not in ("click", "input", "select_change", "checkbox", "radio", "hover"):
                    continue
                role = (ev.get("role") or "").lower() if ev_type == "click" else None
                if ev_type == "click":
                    label = (ev.get("text") or "").strip()
                    keyword = (label or role or "").strip().lower()
                    method_l = "getbyrole" if role else "locator"
                    sel_expr = ""  # not used when deriving from JSON directly
                elif ev_type == "select_change":  # dropdown selection
                    field_name = (ev.get("fieldName") or ev.get("name") or ev.get("label") or "").strip()
                    label = field_name
                    keyword = (field_name or "").strip().lower()
                    method_l = "getbylabel"
                    sel_expr = ""
                elif ev_type == "checkbox":  # checkbox toggle
                    field_name = (ev.get("fieldName") or ev.get("name") or "").strip()
                    label = field_name
                    keyword = (field_name or "").strip().lower()
                    method_l = "getbyrole"
                    role = "checkbox"
                    sel_expr = ""
                elif ev_type == "radio":  # radio selection
                    field_name = (ev.get("fieldName") or ev.get("groupLabel") or ev.get("name") or "").strip()
                    label = field_name
                    keyword = (field_name or "").strip().lower()
                    method_l = "getbyrole"
                    role = "radio"
                    sel_expr = ""
                elif ev_type == "hover":  # hover action
                    label = (ev.get("text") or "").strip()
                    keyword = (label or "").strip().lower()
                    method_l = "getbytext"
                    sel_expr = ""
                else:  # input
                    field_name = (ev.get("fieldName") or ev.get("name") or "").strip()
                    label = field_name
                    keyword = (field_name or "").strip().lower()
                    method_l = "getbylabel"
                    sel_expr = ""

                if not keyword:
                    continue

                alias_base = _titleize(keyword)
                prefix = _alias_prefix(method_l, role)
                alias = f"{prefix}{alias_base}".strip()
                alias = alias[0].lower() + alias[1:]  # ensure lowercase first letter

                key = keyword

                if key not in suggestions:
                    suggestions[key] = alias


        return suggestions

    # Fallback: parse Playwright JS codegen
    content = path.read_text(encoding="utf-8").splitlines()

    pattern = re.compile(
        r"page\.(locator|getBy[A-Za-z]+)\((.*?)\)\.(fill|click|selectOption|check|uncheck)\((.*?)\)\s*;?"
    )

    for line in content:
        m = pattern.search(line)
        if not m:
            continue
        method, sel_expr, _, _ = m.groups()
        method_l = method.lower()
        role = None
        label = None
        keyword = None

        if method == "getByRole":
            # getByRole('button', { name: 'Login' })
            role_m = re.search(r"['\"]([^'\"]+)['\"]", sel_expr)
            role = role_m.group(1).lower() if role_m else None
            name_m = re.search(r"name\s*:\s*['\"]([^'\"]+)['\"]", sel_expr)
            label = name_m.group(1) if name_m else None
            keyword = (label or role or "").strip().lower()
        elif method in ("getByLabel", "getByPlaceholder", "getByText"):
            label = _string_literal(sel_expr)
            keyword = (label or "").strip().lower()
        elif method == "locator":
            selector = sel_expr
            kw = _extract_from_css(selector) or selector
            keyword = (kw or "").strip().strip("'\"").lower()
        else:
            # Unknown getBy* method; try to extract a string literal
            label = _string_literal(sel_expr)
            keyword = (label or "").strip().lower()

        if not keyword:
            continue

        # Normalize keyword spaces/underscores for display alias
        alias_base = _titleize(keyword)

        # Select prefix
        prefix = _alias_prefix(method_l, role)

        # Special-case: text inputs (common CSS locator for input[name="foo"]) should be txt_
        if prefix == "ctrl_" and method == "locator" and re.search(r"\binput\b", sel_expr, re.IGNORECASE):
            prefix = "txt_"

        # Construct alias
        alias = f"{prefix}{alias_base}"

        # Store suggestion if new
        key = keyword
        
        if key not in suggestions:  
            suggestions[key] = alias


    return suggestions


# ----------------------------- IO / merge ---------------------------------

def backup_file(src_path: Path, logs_dir: Path = Path("logs")) -> Optional[Path]:
    if not src_path.exists():
        return None
    logs_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    dst = logs_dir / f"alias_mapping_{ts}.json"
    try:
        dst.write_text(src_path.read_text(encoding="utf-8"), encoding="utf-8")
        return dst
    except Exception:
        return None


def write_json(path: Path, data: Dict[str, Any]):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def run(input_file: str, out_file: Optional[str], merge_file: Optional[str]) -> Dict[str, str]:
    sugg = parse_app_flow(input_file)

    if merge_file:
        merge_path = Path(merge_file)
        existing: Dict[str, str] = {}
        if merge_path.exists():
            try:
                raw = merge_path.read_text(encoding="utf-8")
                # Strip potential UTF-8 BOM
                raw = raw.lstrip("\ufeff")
                existing = json.loads(raw)
            except Exception:
                print(f"[WARN] Could not parse existing mapping at {merge_file}; starting fresh.")
                existing = {}
        # Backup before updating
        backup_path = backup_file(merge_path)
        # Merge: preserve existing keys; add new ones if missing
        added = 0
        for k, v in sugg.items():
            if k not in existing:
                existing[k] = v
                added += 1
        write_json(merge_path, existing)
        print(f"[OK] Updated alias mapping: {merge_path}")
        if backup_path:
            print(f"   - Backup saved: {backup_path}")
        print(f"   - Keys existing: {len(existing) - added}")
        print(f"   - Keys added: {added}")
        return existing

    # No merge: must have out_file
    if not out_file:
        print("[FAIL] --out is required when --merge is not provided")
        sys.exit(2)

    out_path = Path(out_file)
    write_json(out_path, sugg)
    print(f"[OK] Wrote new alias mapping: {out_path}")
    print(f"   - Keys: {len(sugg)}")
    return sugg


# ----------------------------- CLI ---------------------------------

def main():
    ap = argparse.ArgumentParser(description="Generate alias_mapping.json from Playwright codegen or JSON event logs")
    ap.add_argument("--input", required=True, help="Path to Playwright codegen JavaScript file or JSON event log")
    ap.add_argument("--out", required=False, help="Output path for new alias_mapping.json (when not merging)")
    ap.add_argument("--merge", required=False, help="Existing alias_mapping.json to update in place (backup created)")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    if args.merge and args.out and Path(args.merge) != Path(args.out):
        print("[INFO] --merge provided; updating merge path in place and ignoring --out.")

    project = getattr(args, "project", None)
    input_p = _resolve_project_path(project, args.input)
    out_p = _resolve_project_path(project, args.out)
    merge_p = _resolve_project_path(project, args.merge)

    return run(input_p, out_p, merge_p)


if __name__ == "__main__":
    main()

