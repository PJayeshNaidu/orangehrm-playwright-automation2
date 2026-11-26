#!/usr/bin/env python3
"""
Enhanced mcp_to_json.py
---------------------------------------
Implements full Section 4️⃣ pipeline requirements:

A. Merge enriched Learn Mode metadata (from app_json.json + screens.json + enrich_navigation_locator.py)
B. MCP live validation of locators (readonly/mandatory/popup detection/selector uniqueness)
C. Semantic enrichment (error classification, popup classification, reusable components, data types)
D. Merge TSTC expectations with UI metadata
E. Produce enriched navigation_locator.json ready for:
    • Gherkin generation
    • Stepdefs
    • POMs
    • Playwright specs
    • Reusable component registry

PLUS (NEW - per Nov 21 review):
F. Promote UI messages/popups/inline errors into synthetic, alias-backed controls per page:
    - msg_<type>_<normKey(text)>
    - err_<normKey(label_or_text)>
    - popup_<normKey(text)>
    Deduped by (page, fieldType, normKey(text))

---------------------------------------
Designed for SAFE incremental modernization:
- 100% backward compatible
- Idempotent merges
- MCP calls minimized (only missing/ambiguous selectors)
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import re
import hashlib

# Existing imports
from .locator_utils import (
    validate_locator,
    merge_with_stats,
    update_changelog,
    backup_previous,
)

from .mcp_connector import MCPConnector

# ──────────────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────────────

def _normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip()).lower()

def _norm_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", _normalize(s)).strip("_")

def _component_id(label: str, selector: str) -> str:
    base = _norm_key(label or "field")
    suf = hashlib.sha1((selector or "").encode()).hexdigest()[:6].upper()
    return f"{base}_COMP_{suf}"

def _load_json(path: Optional[str]) -> Any:
    if not path:
        return None
    p = Path(path)
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None

def _safe_selector(sel: str) -> str:
    return (sel or "").strip()

def _deep_get(d: Dict[str, Any], path: List[str], default=None):
    cur = d
    for k in path:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(k)
    return cur if cur is not None else default

# ──────────────────────────────────────────────────────────────────────────────
# SEMANTIC CLASSIFICATION LOGIC
# ──────────────────────────────────────────────────────────────────────────────

def classify_error_message(msg: str) -> str:
    """
    Classify error message into:
    - validation_error
    - business_rule_error
    - api_error
    - generic_error
    """
    m = (msg or "").lower()
    if any(k in m for k in ["required", "must enter", "mandatory", "invalid", "format", "please enter"]):
        return "validation_error"
    if any(k in m for k in ["not allowed", "cannot proceed", "rule", "limit", "exceeds", "not eligible"]):
        return "business_rule_error"
    if any(k in m for k in ["server", "internal", "503", "failed", "timeout", "unavailable", "error code"]):
        return "api_error"
    return "generic_error"

def classify_popup_message(msg: str) -> str:
    m = (msg or "").lower()
    if any(k in m for k in ["confirm", "are you sure", "proceed", "approve", "reject"]):
        return "confirmation"
    if any(k in m for k in ["error", "failed", "unable", "declined"]):
        return "api_error"
    if any(k in m for k in ["success", "completed", "done", "submitted", "approved"]):
        return "success"
    if any(k in m for k in ["warning", "attention", "note"]):
        return "warning"
    return "confirmation"

def infer_data_type(field_meta: Dict[str, Any]) -> str:
    """
    Infer field data types using patterns, max/min, ocr labels, etc.
    """
    lbl = _normalize(field_meta.get("label", ""))
    ftype = (field_meta.get("type") or field_meta.get("dataType") or "").lower()
    if "date" in lbl or ftype == "date":
        return "date"
    if "amount" in lbl or "currency" in lbl or ftype in ("number", "currency", "decimal"):
        return "currency"
    if "email" in lbl:
        return "email"
    if "phone" in lbl or "mobile" in lbl:
        return "phone"
    if ftype:
        return ftype
    return "text"

# ──────────────────────────────────────────────────────────────────────────────
# MCP VALIDATION LOGIC
# ──────────────────────────────────────────────────────────────────────────────

def mcp_validate_field(
    connector: MCPConnector,
    page_name: str,
    field_alias: str,
    control_meta: Dict[str, Any],
    page_url: Optional[str],
    options: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Call MCP /inspect endpoint to validate:
        - readonly state
        - required state
        - selector uniqueness
        - popup state
        - live DOM attributes
        - (optional) live messages/popups/errors if MCP returns them
    """
    try:
        result = connector.inspect_control(
            page_name=page_name,
            control_alias=field_alias,
            start_url=page_url,
            existing=control_meta,
            options=options,
        )
        return result or {}
    except Exception as ex:
        print(f"⚠ MCP validation failed for {page_name}.{field_alias}: {ex}")
        return {}

# ──────────────────────────────────────────────────────────────────────────────
# MESSAGE PROMOTION (NEW)
# ──────────────────────────────────────────────────────────────────────────────

def _canon_field_type(ft: str) -> str:
    ft = (ft or "").lower()
    if ft in ("popup", "modal", "dialog"):
        return "popup"
    if ft in ("error", "inline_error", "validation_error"):
        return "error"
    return "message"

def _severity_from_message(field_type: str, msg_text: str) -> str:
    if field_type == "popup":
        return classify_popup_message(msg_text)
    if field_type == "error":
        return classify_error_message(msg_text)
    # generic message/toast/banner
    m = (msg_text or "").lower()
    if any(k in m for k in ["success", "completed", "done", "submitted", "approved"]):
        return "success"
    if any(k in m for k in ["warning", "attention", "note"]):
        return "warning"
    if any(k in m for k in ["error", "failed", "unable", "invalid"]):
        # might be validation/business/api; use error classifier
        return classify_error_message(msg_text)
    return "confirmation"

def assign_message_to_page(
    locator: Dict[str, Any],
    msg: Dict[str, Any],
) -> Optional[str]:
    """
    App-agnostic page assignment heuristic.
    Priority:
      1) msg.page / msg.page_id / msg.screen_name
      2) match by selector within page controls
      3) match by url if available in page.meta.url / msg.url
    """
    if not isinstance(msg, dict):
        return None

    # 1) explicit page hint
    page_hint = msg.get("page") or msg.get("page_id") or msg.get("screen_name")
    if page_hint and page_hint in (locator.get("pages") or {}):
        return page_hint

    sel = _safe_selector(msg.get("selector"))
    url = msg.get("url")

    pages = locator.get("pages") or {}
    for page_id, page in pages.items():
        controls = page.get("controls") or page.get("locators") or {}
        if sel:
            for _, ctrl in controls.items():
                csel = _safe_selector(ctrl.get("selector") or ctrl.get("locator"))
                if csel and csel == sel:
                    return page_id

        # 3) url match (best effort)
        page_url = _deep_get(page, ["meta", "url"])
        if url and page_url and str(url) in str(page_url):
            return page_id

    return None

def promote_messages_into_controls(
    locator: Dict[str, Any],
    page_id: str,
    messages: List[Dict[str, Any]],
):
    """
    Materialize each message/popup/error into a synthetic control.
    Deduped by (page, fieldType, normKey(text)).
    Never removes existing controls.
    Idempotent.
    """
    if not messages:
        return

    pages = locator.setdefault("pages", {})
    page = pages.setdefault(page_id, {})
    controls = page.get("controls") or page.get("locators") or {}
    if not isinstance(controls, dict):
        controls = {}
    page["controls"] = controls  # canonicalize to controls

    # Build dedupe set from existing synthetic controls
    existing_keys = set()
    for a, c in controls.items():
        if not isinstance(c, dict):
            continue
        ft = _canon_field_type(c.get("fieldType"))
        txt = c.get("messageText") or c.get("label") or a
        existing_keys.add((page_id, ft, _norm_key(str(txt))))

    for msg in messages:
        if not isinstance(msg, dict):
            continue

        msg_text = (msg.get("messageText") or msg.get("text") or msg.get("message") or "").strip()
        if not msg_text:
            continue

        raw_ft = msg.get("fieldType") or msg.get("type") or msg.get("kind")
        field_type = _canon_field_type(str(raw_ft))
        nk = _norm_key(msg_text)
        dedupe_key = (page_id, field_type, nk)
        if dedupe_key in existing_keys:
            continue

        # alias rules
        if field_type == "popup":
            alias = f"popup_{nk}"
        elif field_type == "error":
            # if label exists use that, else text key
            label_key = _norm_key(msg.get("label") or "") or nk
            alias = f"err_{label_key}"
        else:
            severity = _severity_from_message(field_type, msg_text)
            alias = f"msg_{severity}_{nk}"

        # ensure alias uniqueness on page
        if alias in controls:
            i = 2
            while f"{alias}_{i}" in controls:
                i += 1
            alias = f"{alias}_{i}"

        selector = msg.get("selector") or msg.get("locator") or msg.get("css") or None
        selector = _safe_selector(selector) or None

        severity = _severity_from_message(field_type, msg_text)

        controls[alias] = {
            "selector": selector,
            "label": msg.get("label") or msg_text,
            "fieldType": field_type,                 # message|popup|error
            "messageText": msg_text,
            "severity": severity,                    # success|validation_error|business_rule_error|api_error|warning|confirmation
            "verificationCandidate": True,
        }

        existing_keys.add(dedupe_key)

def collect_page_messages(
    learn_json: Dict[str, Any],
    screens_json: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """
    Collect all messages/popups/inline errors from Learn & Screens artifacts.
    Normalizes keys into {selector, messageText, fieldType, label, page?}.
    """
    out: List[Dict[str, Any]] = []

    def _add_many(items, field_type: str):
        if not items:
            return
        for it in items:
            if not isinstance(it, dict):
                continue
            out.append({
                "selector": it.get("selector") or it.get("locator"),
                "messageText": it.get("messageText") or it.get("text") or it.get("message"),
                "label": it.get("label") or it.get("fieldLabel"),
                "fieldType": field_type,
                "page": it.get("page") or it.get("page_id") or it.get("screen_name"),
                "url": it.get("url"),
            })

    _add_many(learn_json.get("messages", []), "message")
    _add_many(learn_json.get("popups", []), "popup")
    _add_many(learn_json.get("inline_errors", []), "error")
    _add_many(learn_json.get("inlineErrors", []), "error")  # tolerate alt key

    # Screens.json may store per-screen "messages"/"popups"
    if isinstance(screens_json, dict):
        for sc in screens_json.get("screens", []):
            if not isinstance(sc, dict):
                continue
            page = sc.get("screen_name") or sc.get("stable_id") or sc.get("name")
            msgs = sc.get("messages") or []
            pops = sc.get("popups") or []
            errs = sc.get("inline_errors") or sc.get("errors") or []

            _add_many(
                [{"messageText": m, "page": page} if isinstance(m, str) else {**m, "page": page} for m in msgs],
                "message"
            )
            _add_many(
                [{"messageText": m, "page": page} if isinstance(m, str) else {**m, "page": page} for m in pops],
                "popup"
            )
            _add_many(
                [{"messageText": m, "page": page} if isinstance(m, str) else {**m, "page": page} for m in errs],
                "error"
            )

    # Deduplicate raw list (selector/text/type/page)
    uniq = []
    seen = set()
    for m in out:
        key = (
            m.get("page") or "",
            _canon_field_type(m.get("fieldType")),
            _norm_key(m.get("messageText") or ""),
            _safe_selector(m.get("selector") or "")
        )
        if key in seen:
            continue
        seen.add(key)
        uniq.append(m)

    return uniq

# ──────────────────────────────────────────────────────────────────────────────
# MERGE FROM LEARN MODE + SCREENS MODEL
# ──────────────────────────────────────────────────────────────────────────────

def merge_learn_metadata_into_locator(
    locator: Dict[str, Any],
    learn_json: Dict[str, Any],
    screens_json: Dict[str, Any],
):
    """
    Requirement 4A.
    Merge:
        - readonly fields
        - mandatory fields
        - display fields
        - popup messages
        - inline errors
        - user verification marks
        - OCR labels
        - navigation events
    """
    if not isinstance(locator.get("pages"), dict):
        locator["pages"] = {}

    # Combine Learn Mode metadata
    readonly_fields = {f.get("selector") for f in learn_json.get("readonly_fields", []) if isinstance(f, dict)}
    mandatory_fields = {f.get("selector") for f in learn_json.get("mandatory_fields", []) if isinstance(f, dict)}
    display_fields = {f.get("selector") for f in learn_json.get("display_fields", []) if isinstance(f, dict)}

    popup_messages = learn_json.get("popups", []) or []
    inline_errors = learn_json.get("inline_errors", []) or []
    human_marks = learn_json.get("human_marked_verifications", []) or []
    nav_events = learn_json.get("navigation_events", []) or []

    # Fallback to keyframes for v2 logs (Risk 1 fix)
    if not display_fields and learn_json.get("keyframes"):
        for kf in learn_json.get("keyframes") or []:
            if isinstance(kf, dict):
                for f in kf.get("display_fields") or []:
                    if isinstance(f, dict) and f.get("selector"):
                        display_fields.add(f.get("selector"))
                if not popup_messages and kf.get("popups"):
                    popup_messages.extend(kf.get("popups"))
                if not inline_errors and kf.get("inline_errors"):
                    inline_errors.extend(kf.get("inline_errors"))

    # FIELD-LEVEL MERGE
    for page_id, page in locator["pages"].items():
        controls = page.get("controls") or page.get("locators") or {}
        if not isinstance(controls, dict):
            continue

        for ctrl_key, ctrl in controls.items():
            if not isinstance(ctrl, dict):
                continue

            selector = _safe_selector(ctrl.get("selector") or ctrl.get("locator"))

            if selector in readonly_fields:
                ctrl["readonly"] = True

            if selector in mandatory_fields:
                ctrl["mandatory"] = True

            if selector in display_fields:
                ctrl["fieldType"] = "display"

            # Attach popup/error samples from learn
            ctrl.setdefault("errorMessageCandidates", [])
            ctrl.setdefault("popupMessage", None)

            # Inline errors
            for err in inline_errors:
                if isinstance(err, dict) and _safe_selector(err.get("selector")) == selector:
                    txt = err.get("messageText") or err.get("text")
                    if txt and txt not in ctrl["errorMessageCandidates"]:
                        ctrl["errorMessageCandidates"].append(txt)

            # Popups
            for pop in popup_messages:
                if isinstance(pop, dict) and _safe_selector(pop.get("selector")) == selector:
                    ctrl["popupMessage"] = pop.get("messageText") or pop.get("text")

            # Human marks
            for mark in human_marks:
                if isinstance(mark, dict) and _safe_selector(mark.get("selector")) == selector:
                    ctrl["userMarkedVerification"] = True
                    ctrl["verificationCandidate"] = True

        # PAGE-LEVEL MERGE (metadata)
        meta = page.setdefault("meta", {})
        meta.setdefault("navigationEvents", nav_events)

    return locator

# ──────────────────────────────────────────────────────────────────────────────
# MERGE TSTC EXPECTATIONS
# ──────────────────────────────────────────────────────────────────────────────

def merge_tstc_expectations(
    locator: Dict[str, Any],
    tstc: List[Dict[str, Any]],
):
    """
    Requirement 4D:
    - expected messages
    - expected popups
    - expected field values
    - conditional navigation
    """
    for step in tstc:
        page = step.get("page")
        alias = step.get("alias")
        expected = step.get("expected")

        if not page or not alias:
            continue
        page_block = locator.get("pages", {}).get(page)
        if not page_block:
            continue

        controls = page_block.get("controls", {})
        if not isinstance(controls, dict):
            continue
        ctrl = controls.get(alias)
        if not isinstance(ctrl, dict):
            continue

        if expected:
            ctrl.setdefault("assertions", {})
            ctrl["assertions"]["expectedValue"] = expected

    return locator

# ──────────────────────────────────────────────────────────────────────────────
# MAIN mcp_to_json ENHANCED
# ──────────────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(description="Enhanced MCP enrichment for navigation_locator.json")
    ap.add_argument("--locator", required=True, help="navigation_locator.json to update")
    ap.add_argument("--tstc", required=False, help="tstc_enriched markdown file")
    ap.add_argument("--learn", required=False, help="app_json_<scenario>.json (Learn Mode enriched)")
    ap.add_argument("--screens", required=False, help="enhanced screens.json")
    ap.add_argument("--url", required=False, help="Start URL")
    ap.add_argument("--mcp-url", required=False, help="MCP base URL")
    ap.add_argument("--mcp-inspect-endpoint", default="/mcp/inspect")
    ap.add_argument("--mcp-llm", required=False)
    ap.add_argument("--dry-run", action="store_true")

    args = ap.parse_args()

    # Load all inputs
    locator = _load_json(args.locator) or {"pages": {}}
    learn_json = _load_json(args.learn) or {}
    screens_json = _load_json(args.screens) or {}

    # Step 1: Merge enriched Learn metadata (Requirement A)
    locator = merge_learn_metadata_into_locator(locator, learn_json, screens_json)

    # Step 1b (NEW): Collect Learn+Screens messages and promote into controls (pre-MCP)
    raw_msgs = collect_page_messages(learn_json, screens_json)
    if raw_msgs:
        for msg in raw_msgs:
            pid = assign_message_to_page(locator, msg)
            if pid:
                promote_messages_into_controls(locator, pid, [msg])
            else:
                # could not assign; keep as page-meta for later debugging
                locator.setdefault("unassigned_messages", [])
                locator["unassigned_messages"].append(msg)

    # Step 2: Parse TSTC enriched (Requirement D)
    tstc_steps = []
    if args.tstc and Path(args.tstc).exists():
        for line in Path(args.tstc).read_text(encoding="utf-8").splitlines():
            if "[" in line and "|" in line:
                try:
                    meta = line[line.rfind("[")+1: line.rfind("]")]
                    parts = [p.strip() for p in meta.split("|")]
                    entry = {
                        "page": parts[0] if len(parts) > 0 else None,
                        "action": parts[1] if len(parts) > 1 else None,
                        "alias": parts[2] if len(parts) > 2 else None,
                        "expected": parts[3] if len(parts) > 3 else None,
                    }
                    tstc_steps.append(entry)
                except Exception:
                    pass

    locator = merge_tstc_expectations(locator, tstc_steps)

    # Step 3: MCP Validation pass (Requirement B)
    connector = None
    if args.mcp_url:
        connector = MCPConnector(
            base_url=args.mcp_url,
            endpoint="/mcp/navigate",
            inspect_endpoint=args.mcp_inspect_endpoint,
        )

    if connector:
        options = {}
        if args.mcp_llm:
            options["llm_provider"] = args.mcp_llm

        # Collect MCP-detected message candidates during existing inspect pass
        mcp_msgs_by_page: Dict[str, List[Dict[str, Any]]] = {}

        for page_id, page in locator.get("pages", {}).items():
            controls = page.get("controls") or {}
            if not isinstance(controls, dict):
                continue

            for alias, ctrl in controls.items():
                if not isinstance(ctrl, dict):
                    continue

                sel = ctrl.get("selector") or ctrl.get("locator")

                # Perform MCP validation only if selector missing or placeholder
                if not sel or ctrl.get("status") == "placeholder":
                    mcp_data = mcp_validate_field(
                        connector,
                        page_name=page_id,
                        field_alias=alias,
                        control_meta=ctrl,
                        page_url=args.url,
                        options=options,
                    )
                    if mcp_data:
                        # Merge MCP live insight for the control
                        if "locator" in mcp_data:
                            ctrl["selector"] = mcp_data["locator"]
                        if "readonly" in mcp_data:
                            ctrl["readonly"] = mcp_data["readonly"]
                        if "required" in mcp_data:
                            ctrl["mandatory"] = mcp_data["required"]
                        if "popup" in mcp_data:
                            ctrl["popupDetected"] = mcp_data["popup"]

                        if "dataType" in mcp_data:
                            ctrl["dataType"] = mcp_data["dataType"]

                        err = mcp_data.get("errorMessage")
                        if err:
                            ctrl.setdefault("errorMessageCandidates", [])
                            if err not in ctrl["errorMessageCandidates"]:
                                ctrl["errorMessageCandidates"].append(err)

                        if "affects" in mcp_data:
                            ctrl["affects"] = mcp_data["affects"]

                        # Semantic classification on control errors/popups
                        if "errorMessageCandidates" in ctrl:
                            ctrl["semanticErrorType"] = classify_error_message(
                                " ".join(ctrl["errorMessageCandidates"])
                            )

                        if ctrl.get("popupMessage"):
                            ctrl["semanticPopupType"] = classify_popup_message(
                                ctrl.get("popupMessage")
                            )

                        if not ctrl.get("componentId"):
                            ctrl["componentId"] = _component_id(
                                ctrl.get("label", alias), ctrl.get("selector", "")
                            )

                        # --- NEW: Harvest MCP-detected page messages if MCP returned them ---
                        # We do NOT add any extra MCP calls; only consume what inspect returned.
                        # Accept multiple possible key names to remain app-agnostic.
                        mcp_messages = (
                            mcp_data.get("messages")
                            or mcp_data.get("pageMessages")
                            or mcp_data.get("toasts")
                            or mcp_data.get("alerts")
                            or []
                        )
                        mcp_popups = mcp_data.get("popups") or mcp_data.get("dialogs") or []
                        mcp_inline = (
                            mcp_data.get("inline_errors")
                            or mcp_data.get("inlineErrors")
                            or mcp_data.get("fieldErrors")
                            or []
                        )

                        for mm in mcp_messages:
                            if isinstance(mm, dict):
                                mcp_msgs_by_page.setdefault(page_id, []).append({
                                    "selector": mm.get("selector") or mm.get("locator"),
                                    "messageText": mm.get("messageText") or mm.get("text") or mm.get("message"),
                                    "fieldType": "message",
                                    "page": page_id,
                                })
                            elif isinstance(mm, str):
                                mcp_msgs_by_page.setdefault(page_id, []).append({
                                    "messageText": mm,
                                    "fieldType": "message",
                                    "page": page_id,
                                })

                        for pp in mcp_popups:
                            if isinstance(pp, dict):
                                mcp_msgs_by_page.setdefault(page_id, []).append({
                                    "selector": pp.get("selector") or pp.get("locator"),
                                    "messageText": pp.get("messageText") or pp.get("text") or pp.get("message"),
                                    "fieldType": "popup",
                                    "page": page_id,
                                })
                            elif isinstance(pp, str):
                                mcp_msgs_by_page.setdefault(page_id, []).append({
                                    "messageText": pp,
                                    "fieldType": "popup",
                                    "page": page_id,
                                })

                        for ee in mcp_inline:
                            if isinstance(ee, dict):
                                mcp_msgs_by_page.setdefault(page_id, []).append({
                                    "selector": ee.get("selector") or ee.get("locator"),
                                    "messageText": ee.get("messageText") or ee.get("text") or ee.get("message"),
                                    "label": ee.get("label") or ee.get("fieldLabel"),
                                    "fieldType": "error",
                                    "page": page_id,
                                })
                            elif isinstance(ee, str):
                                mcp_msgs_by_page.setdefault(page_id, []).append({
                                    "messageText": ee,
                                    "fieldType": "error",
                                    "page": page_id,
                                })

                # Data type inference fallback
                ctrl.setdefault("dataType", infer_data_type(ctrl))

            # Promote any MCP-collected messages for this page
            if page_id in mcp_msgs_by_page:
                promote_messages_into_controls(locator, page_id, mcp_msgs_by_page[page_id])

    # Step 4: Final validation and write output
    ok, errors = validate_locator(locator)
    if not ok:
        print("❌ Locator validation failed:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    if args.dry_run:
        print("✅ DRY RUN: Locator validation successful.")
        sys.exit(0)

    backup = backup_previous(Path(args.locator), Path("logs"))
    Path(args.locator).write_text(json.dumps(locator, indent=2), encoding="utf-8")

    print("✅ Enriched locator successfully updated.")
    print("Backup:", backup)


if __name__ == "__main__":
    main()
