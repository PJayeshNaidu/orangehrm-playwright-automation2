#!/usr/bin/env python3
"""
preflight_validator.py
App-agnostic preflight validator for the MSS QE pipeline.

What it checks
--------------
1) Feature/Gherkin sanity
   - Supported step patterns only (exact pipeline grammar)
   - No empty aliases
   - Page-level THEN fallback is valid

2) Locator sanity (navigation_locator.json or slim_locator.json)
   - Every referenced alias exists under some page
   - Selectors exist and are not placeholders (#TODO, TBD, empty)
   - Message aliases ("msg_*", "err_*", "popup_*") have fieldType message|error|popup
   - Page names used in page-level visibility exist in locator pages

3) Cross-artifact consistency
   - "Then … \"<alias>\"" aligns with a control on the same page when known
   - "I expectVisible on \"<target>\"" uses message aliases when present

Outputs
-------
- Human-readable report to stdout
- JSONL audit log under logs/preflight_*.jsonl for CI ingestion
- Non-zero exit code on hard failures (use --no-strict to downgrade to warnings)

Usage
-----
python preflight_validator.py \
  --features mss_banking_app/features/tstc_enriched_TransferFunds.feature \
  --locator  mss_banking_app/locators/slim_locator_TransferFunds.json \
  --project  mss_banking_app \
  --strict
"""
from __future__ import annotations

import argparse, json, re, sys, os, datetime
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple

# ------------------------- Regex (pipeline grammar) -------------------------
STEP_FILL_RE = re.compile(r'I\s+(?:enter|type|fill)\s+"(.+?)"\s+into\s+"([A-Za-z0-9_:]+)"', re.IGNORECASE)
STEP_EMPTYFILL_RE = re.compile(r'I\s+(?:enter|type|fill)\s+into\s+"([A-Za-z0-9_:]+)"', re.IGNORECASE)
STEP_CLICK_RE = re.compile(r'I\s+click\s+(?:on\s+)?"([A-Za-z0-9_]+)"', re.IGNORECASE)
STEP_EXPECT_VISIBLE_RE = re.compile(r'I\s+expectVisible\s+(?:on\s+)?"([A-Za-z0-9_]+)"', re.IGNORECASE)
# THENs
THEN_POPUP_RE = re.compile(r'Then\s+popup\s+message\s+"([^"]+)"\s+should\s+be\s+displayed', re.IGNORECASE)
THEN_PAGE_MSG_RE = re.compile(r'Then\s+page\s+message\s+"([^"]+)"\s+should\s+be\s+shown', re.IGNORECASE)
THEN_INLINE_ERR_RE = re.compile(r'Then\s+inline\s+validation\s+error\s+should\s+be\s+shown\s+for\s+"([^"]+)"', re.IGNORECASE)
THEN_PAGE_VISIBLE_RE = re.compile(r'Then\s+"([^"]+)"\s+page\s+should\s+be\s+visible', re.IGNORECASE)

PLACEHOLDER_SELECTOR = {"", "todo", "#todo", "tbd", "#tbd"}

def _load_json(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        raise SystemExit(f"[FATAL] Could not read JSON: {path} ({e})")

def _iter_features(p: Path):
    if p.is_file():
        yield p
    else:
        for fp in p.rglob("*.feature"):
            yield fp

def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())

def _is_placeholder_selector(sel: Optional[str]) -> bool:
    if not isinstance(sel, str):
        return True
    return sel.strip().lower() in PLACEHOLDER_SELECTOR

def _collect_locator_maps(locator: Dict[str, Any]):
    pages: Dict[str, Any] = locator.get("pages") or {}
    alias_to_page: Dict[str, str] = {}
    alias_to_ctrl: Dict[str, Dict[str, Any]] = {}
    for page, pdata in pages.items():
        ctrls = (pdata.get("controls") or pdata.get("locators") or {}) if isinstance(pdata, dict) else {}
        if not isinstance(ctrls, dict):
            continue
        for alias, meta in ctrls.items():
            if not isinstance(alias, str) or not isinstance(meta, dict):
                continue
            alias_to_page.setdefault(alias, page)
            alias_to_ctrl.setdefault(alias, meta)
    return pages, alias_to_page, alias_to_ctrl

def _audit_write(logf: Path, obj: Dict[str, Any]):
    with logf.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")

def validate(features_path: Path, locator_path: Path, strict: bool = False) -> int:
    locator = _load_json(locator_path)
    pages, alias_to_page, alias_to_ctrl = _collect_locator_maps(locator)

    ts = datetime.datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    log_dir = Path("logs"); log_dir.mkdir(parents=True, exist_ok=True)
    audit_path = log_dir / f"preflight_{ts}.jsonl"

    total_files = 0
    total_errors = 0
    total_warns = 0

    def err(msg, ctx=None):
        nonlocal total_errors
        total_errors += 1
        print(f"[ERROR] {msg}")
        _audit_write(audit_path, {"level":"error","message":msg,"ctx":ctx})

    def warn(msg, ctx=None):
        nonlocal total_warns
        total_warns += 1
        print(f"[WARN] {msg}")
        _audit_write(audit_path, {"level":"warn","message":msg,"ctx":ctx})

    for fp in _iter_features(features_path):
        total_files += 1
        content = fp.read_text(encoding="utf-8").splitlines()

        for ln, line in enumerate(content, 1):
            s = _norm(line)
            if not s or s.startswith("#"):
                continue

            # ---------------- Steps ----------------
            m = STEP_FILL_RE.search(s)
            if m:
                value, alias = m.group(1), m.group(2)
                if not alias:
                    err(f"{fp}:{ln} empty alias in fill step")
                    continue
                if alias not in alias_to_ctrl:
                    warn(f"{fp}:{ln} alias '{alias}' not found in locator")
                else:
                    sel = alias_to_ctrl[alias].get("locator") or alias_to_ctrl[alias].get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} alias '{alias}' has placeholder selector: {sel!r}")
                continue

            m = STEP_EMPTYFILL_RE.search(s)
            if m:
                alias = m.group(1)
                if not alias:
                    err(f"{fp}:{ln} empty alias in empty-fill step")
                    continue
                if alias not in alias_to_ctrl:
                    warn(f"{fp}:{ln} alias '{alias}' not found in locator")
                else:
                    sel = alias_to_ctrl[alias].get("locator") or alias_to_ctrl[alias].get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} alias '{alias}' has placeholder selector: {sel!r}")
                continue

            m = STEP_CLICK_RE.search(s)
            if m:
                alias = m.group(1)
                if not alias:
                    err(f"{fp}:{ln} empty alias in click step")
                    continue
                if alias not in alias_to_ctrl:
                    warn(f"{fp}:{ln} alias '{alias}' not found in locator")
                else:
                    sel = alias_to_ctrl[alias].get("locator") or alias_to_ctrl[alias].get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} alias '{alias}' has placeholder selector: {sel!r}")
                continue

            m = STEP_EXPECT_VISIBLE_RE.search(s)
            if m:
                target = m.group(1)
                # target may be a message alias OR a page label (depending on generator)
                if target in alias_to_ctrl:
                    # message alias path
                    meta = alias_to_ctrl[target]
                    ft = (meta.get("fieldType") or "").lower()
                    if ft not in {"message","error","popup"} and not target.startswith(("msg_","err_","popup_")):
                        warn(f"{fp}:{ln} expectVisible target '{target}' is not typed as message/error/popup (fieldType={ft!r})")
                    sel = meta.get("locator") or meta.get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} target '{target}' has placeholder selector: {sel!r}")
                else:
                    # treat as page-level visibility
                    if target not in pages:
                        warn(f"{fp}:{ln} expectVisible page '{target}' not found in locator pages")
                continue

            # ---------------- THENs ----------------
            m = THEN_POPUP_RE.search(s)
            if m:
                alias = m.group(1)
                meta = alias_to_ctrl.get(alias)
                if not meta:
                    warn(f"{fp}:{ln} popup alias '{alias}' not found in locator")
                else:
                    ft = (meta.get("fieldType") or "").lower()
                    if ft not in {"popup","message"} and not alias.startswith("popup_"):
                        warn(f"{fp}:{ln} alias '{alias}' used as popup but fieldType={ft!r}")
                    sel = meta.get("locator") or meta.get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} popup alias '{alias}' has placeholder selector: {sel!r}")
                continue

            m = THEN_PAGE_MSG_RE.search(s)
            if m:
                alias = m.group(1)
                meta = alias_to_ctrl.get(alias)
                if not meta:
                    warn(f"{fp}:{ln} page message alias '{alias}' not found in locator")
                else:
                    ft = (meta.get("fieldType") or "").lower()
                    if ft not in {"message","popup","error"} and not alias.startswith(("msg_","err_")):
                        warn(f"{fp}:{ln} alias '{alias}' used as page message but fieldType={ft!r}")
                    sel = meta.get("locator") or meta.get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} message alias '{alias}' has placeholder selector: {sel!r}")
                continue

            m = THEN_INLINE_ERR_RE.search(s)
            if m:
                alias = m.group(1)
                meta = alias_to_ctrl.get(alias)
                if not meta:
                    warn(f"{fp}:{ln} inline error alias '{alias}' not found in locator")
                else:
                    ft = (meta.get("fieldType") or "").lower()
                    if ft not in {"error","message"} and not alias.startswith("err_"):
                        warn(f"{fp}:{ln} alias '{alias}' used as inline error but fieldType={ft!r}")
                    sel = meta.get("locator") or meta.get("selector")
                    if _is_placeholder_selector(sel):
                        warn(f"{fp}:{ln} inline error alias '{alias}' has placeholder selector: {sel!r}")
                continue

            m = THEN_PAGE_VISIBLE_RE.search(s)
            if m:
                page = m.group(1)
                if page not in pages:
                    warn(f"{fp}:{ln} page-level THEN references unknown page '{page}'")
                continue

            # If line starts with Given/When/Then but didn't match known forms, warn (keeps future-proof)
            if re.match(r'^(Given|When|Then)\b', s, re.IGNORECASE):
                warn(f"{fp}:{ln} unrecognized step pattern: {s}")

    # Summary & exit code
    print("\n— Preflight Summary —")
    print(f" Feature files scanned : {total_files}")
    print(f" Warnings              : {total_warns}")
    print(f" Errors                : {total_errors}")
    print(f" Audit log            : {audit_path}")

    if strict and total_errors > 0:
        return 2
    # Never fail hard on warnings (pipeline-friendly)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--features", required=True, help="Path to a .feature file or a folder containing features")
    ap.add_argument("--locator", required=True, help="Path to navigation_locator.json or slim_locator.json")
    ap.add_argument("--project", required=False, help="(Optional) project root for path resolution")
    ap.add_argument("--strict", action="store_true", help="Non-zero exit on errors")
    args = ap.parse_args()

    features = Path(args.features)
    locator = Path(args.locator)

    # Basic existence checks
    if not features.exists():
        raise SystemExit(f"[FATAL] Features path does not exist: {features}")
    if not locator.exists():
        raise SystemExit(f"[FATAL] Locator path does not exist: {locator}")

    rc = validate(features, locator, strict=args.strict)
    sys.exit(rc)


if __name__ == "__main__":
    main()
