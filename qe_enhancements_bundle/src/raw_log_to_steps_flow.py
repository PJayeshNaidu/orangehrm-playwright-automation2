"""
Extract a compact, LLM-ready "steps flow" from raw browser event logs.

Reads <project>/raw_logs/app_json_<suffix>.json and produces a numbered
text summary of meaningful user actions, grouped by page.  Strips noise
(keystroke-by-keystroke inputs, lifecycle events, static-asset requests,
duplicate navigations) and keeps only the signal an LLM needs to generate
app flows, scenario docs, and business rules.

Usage (standalone):
    python -m src.raw_log_to_steps_flow \
        --project demo_app --scenario-suffix LoginToApp

    # optionally write to file:
    python -m src.raw_log_to_steps_flow \
        --project demo_app --scenario-suffix LoginToApp \
        --output demo_app/functional/scenarios/steps_flow_LoginToApp.txt
"""
from __future__ import annotations

import argparse
import json
from os import path
import re
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlparse

from .event_parser import parse_events
from .graph_builder import build_navigation_graph
from .journey_extractor import extract_journeys
from .scenario_matcher import select_best_journey


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Event types that carry zero business meaning
_SKIP_TYPES = {"dom_loaded", "load", "initial"}

# Static-asset extensions / path segments to filter from network requests
_STATIC_PATTERNS = re.compile(
    r"\.(js|css|png|jpg|jpeg|gif|svg|ico|woff2?|ttf|eot|map)(\?|$)"
    r"|/static/"
    r"|/images/"
    r"|/fonts/",
    re.I,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_raw_logs(project, suffix, raw_log_override=None):

    if raw_log_override:
        with open(raw_log_override) as f:
            return json.load(f)

    path = os.path.join(project, "raw_logs", f"app_json_{suffix}.json")

    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _normalize_lookup_page(page: str) -> str:
    if not page:
        return ""

    # keep SPA routes exactly as they are
    if "#" in page:
        return page

    # normalize only trailing slash for normal routes
    if page != "/" and page.endswith("/"):
        page = page.rstrip("/")

    return page
    

def _url_path(url: str) -> str:
    """Return just the path portion of a URL (e.g. '/dashboard')."""
    try:
        parsed = urlparse(url)
        path = parsed.path or "/"
        if parsed.fragment:
            return f"{path}#{parsed.fragment}"
        return path
    except Exception:
        return "/"


def _is_api_call(evt: dict) -> bool:
    """True when a network_request targets an API endpoint (not a page/asset)."""
    req_url = evt.get("requestUrl", "")
    method = (evt.get("method") or "").upper()
    if method in ("POST", "PUT", "PATCH", "DELETE"):
        return True
    if "/api/" in req_url:
        return True
    return False


def _is_static_asset(evt: dict) -> bool:
    req_url = evt.get("requestUrl", "")
    return bool(_STATIC_PATTERNS.search(req_url))


def _field_meta_line(dom_meta: dict) -> str:
    """Build a one-line summary of form fields from a dom_metadata dict."""
    parts: List[str] = []
    for key, info in dom_meta.items():
        if not isinstance(info, dict):
            continue
        ftype = info.get("input_type") or info.get("field_type") or "text"
        attrs: List[str] = [ftype]
        if info.get("required"):
            attrs.append("required")
        if info.get("readonly"):
            attrs.append("readonly")
        parts.append(f"{key} ({', '.join(attrs)})")
    return ", ".join(parts)


def _display_text_summary(display_fields: list) -> str:
    """Extract unique visible text labels from display_fields, skip noise."""
    seen: set[str] = set()
    labels: List[str] = []
    # Noise patterns: learn-mode panel, tooling artefacts
    _noise_re = re.compile(r"learn\s*mode|marking:\s*off|shift\+click|dblclick|rightclick", re.I)
    # First pass: collect all raw texts
    all_texts: List[str] = []
    for df in display_fields:
        if not isinstance(df, dict):
            continue
        sel = df.get("selector") or ""
        if "__learn_panel__" in sel:
            continue
        txt = (df.get("text") or "").strip()
        if txt:
            all_texts.append(txt)
    # Build a set of "child" texts to detect container dumps
    text_set = set(all_texts)
    for df in display_fields:
        if not isinstance(df, dict):
            continue
        sel = df.get("selector") or ""
        if "__learn_panel__" in sel:
            continue
        txt = (df.get("text") or "").strip()
        if not txt or len(txt) > 80 or txt.lower() in seen:
            continue
        if _noise_re.search(txt):
            continue
        # Skip container text that concatenates multiple child texts
        # (a container's text contains 2+ other distinct entries as substrings)
        child_count = sum(1 for other in text_set if other != txt and other in txt and len(other) > 3)
        if child_count >= 2:
            continue
        seen.add(txt.lower())
        labels.append(txt)
    return ", ".join(f'"{l}"' for l in labels[:10])


# ---------------------------------------------------------------------------
# Core extraction
# ---------------------------------------------------------------------------

def _collapse_inputs(events: List[dict]) -> List[dict]:
    """Replace keystroke-by-keystroke input events with one event per field
    per continuous sequence.  Keeps the event with the longest value."""
    collapsed: List[dict] = []
    i = 0
    while i < len(events):
        evt = events[i]
        if evt.get("type") != "input":
            collapsed.append(evt)
            i += 1
            continue
        # Accumulate consecutive inputs for the same field on the same page
        field = evt.get("fieldName", "")
        page_url = _url_path(evt.get("url", ""))
        best = evt
        j = i + 1
        while j < len(events):
            nxt = events[j]
            if (
                nxt.get("type") == "input"
                and nxt.get("fieldName") == field
                and _url_path(nxt.get("url", "")) == page_url
            ):
                if len(str(nxt.get("value", ""))) >= len(str(best.get("value", ""))):
                    best = nxt
                j += 1
            else:
                break
        collapsed.append(best)
        i = j
    return collapsed


def _dedup_navigations(events: List[dict]) -> List[dict]:
    """Remove consecutive navigation events to the same URL path."""
    result: List[dict] = []
    last_nav_path: Optional[str] = None
    for evt in events:
        if evt.get("type") == "navigation":
            path = _url_path(evt.get("url", ""))
            if path == last_nav_path:
                continue
            last_nav_path = path
            result.append(evt)
        else:
            last_nav_path = None
            result.append(evt)
    return result


def _dedup_api_calls(events: List[dict]) -> List[dict]:
    """Remove duplicate consecutive API requests (same method + URL)."""
    result: List[dict] = []
    last_api_key: Optional[str] = None
    for evt in events:
        if evt.get("type") == "network_request" and _is_api_call(evt):
            key = f"{evt.get('method')} {evt.get('requestUrl')}"
            if key == last_api_key:
                continue
            last_api_key = key
            result.append(evt)
        else:
            last_api_key = None
            result.append(evt)
    return result



def _extract_page_field_meta(raw: dict) -> Dict[str, dict]:
    """Build a {url_path: dom_metadata_dict} from the raw log's dom_metadata
    or learn_enriched.dom_metadata sections.  Returns the first non-empty
    snapshot per unique URL path."""
    page_meta: Dict[str, dict] = {}

    # Prefer learn_enriched (richer, has documentTitle)
    enriched_list = (raw.get("learn_enriched") or {}).get("dom_metadata") or []
    if not enriched_list and raw.get("keyframes"):
        for kf in raw.get("keyframes") or []:
            if isinstance(kf, dict):
                path = _normalize_lookup_page(kf.get("pathname") or _url_path(kf.get("url", "")))
                df = kf.get("display_fields") or []
                if df:
                    page_display.setdefault(path, df)
    # If not in learn_enriched, check v2 keyframes directly (Risk 1 fix)
    if not enriched_list and raw.get("keyframes"):
        for kf in raw.get("keyframes") or []:
            if isinstance(kf, dict):
                enriched_list.append({
                    "url": kf.get("url", ""),
                    "locationPathname": kf.get("pathname", ""),
                    "documentTitle": kf.get("document_title", ""),
                    "dom_metadata": kf.get("catalog") or {},
                    "display_fields": kf.get("display_fields") or []
                })
    for snap in enriched_list:
        if not isinstance(snap, dict):
            continue
        url = snap.get("url", "")
        path = _normalize_lookup_page(_url_path(url))
        #print(f"Processing page: {path}")
        dm = snap.get("dom_metadata")
        if isinstance(dm, dict) and dm:

            entry = {
                "fields": dm,
                "display": snap.get("display_fields") or [],
                "title": snap.get("documentTitle") or "",
            }
            #print(f"Extracted metadata for {path}: {entry}")

            page_meta[path] = entry

    # Fall back to top-level dom_metadata (array of snapshots)
    top_dm = raw.get("dom_metadata") or []
    if isinstance(top_dm, list):
        for dm in top_dm:
            if not isinstance(dm, dict) or not dm:
                continue
            # Top-level dom_metadata doesn't carry a URL; associate with "/"
            if "/" not in page_meta:
                page_meta["/"] = {"fields": dm, "display": [], "title": ""}


    return page_meta



def _extract_display_fields(raw: dict) -> Dict[str, list]:
    """Build a {url_path: display_fields_list} from learn_enriched."""
    page_display: Dict[str, list] = {}
    enriched_list = (raw.get("learn_enriched") or {}).get("dom_metadata") or []
    if not enriched_list and raw.get("keyframes"):
        for kf in raw.get("keyframes") or []:
            if isinstance(kf, dict):
                path = _normalize_lookup_page(kf.get("pathname") or _url_path(kf.get("url", "")))
                df = kf.get("display_fields") or []
                if df:
                    page_display.setdefault(path, df)
    for snap in enriched_list:
        if not isinstance(snap, dict):
            continue
        path = _normalize_lookup_page(
            snap.get("locationPathname") or _url_path(snap.get("url", ""))
        )
        df = snap.get("display_fields") or []
        if df:
            page_display.setdefault(path, df)

    # Fall back to top-level display_fields
    top_df = raw.get("display_fields")
    if isinstance(top_df, list) and top_df and "/" not in page_display:
        page_display["/"] = top_df

    return page_display


def _extract_event_fields(raw: dict) -> Dict[str, dict]:
    """Extract UI elements referenced in events/actions."""
    event_fields: Dict[str, dict] = {}

    events = raw.get("events") or []
    #print("extracting event fields from events: ", events)
    actions = raw.get("actions") or []
    #print("extracting event fields from actions: ", actions)
    enriched_events = (raw.get("learn_enriched") or {}).get("events") or []

    for ev in events + actions + enriched_events:
        if not isinstance(ev, dict):
            continue

        path_full = _normalize_lookup_page(
            ev.get("locationPathname") or _url_path(ev.get("url", ""))
        )
        path = path_full

        el = ev.get("element")

        # Some logs store UI info directly in the event
        if el:
            key = (el.get("text") or el.get("fieldName") or el.get("label") or el.get("name") or el.get("selector") or "").lower()
            selector = el.get("selector")
            tag = el.get("tag")
            type = el.get("type")
            value = el.get("value")
        else:
            key = (ev.get("text") or ev.get("fieldName") or ev.get("label") or ev.get("name") or ev.get("selector") or "").lower()
            selector = None
            tag = None
            type = ev.get("type")
            value = ev.get("value")

        if not key:
            continue

        existing = event_fields.get(path, {}).get(key)

        # keep longest value (final typed value)
        if existing and existing.get("value") and value:
            if len(value) < len(existing["value"]):
                value = existing["value"]

        event_fields.setdefault(path, {})
        event_fields[path][key] = {
            "key": key,
            "selector": selector,
            "tag": tag,
            "type": type,
            "text": key,
            "value": value,
            "visible": True,
            "dynamic": True
        }

    return event_fields


def _extract_verifications(raw: dict) -> List[dict]:
    """Collect human-marked verifications from events + top-level array."""
    vfs: List[dict] = []
    for v in raw.get("human_marked_verifications") or []:
        if isinstance(v, dict):
            vfs.append(v)
    return vfs


def _normalize_page_for_journey(path: str) -> str:
    """Normalize a URL/path to the same page key used by build_navigation_graph."""
    normalized = _url_path(path)
    if normalized == "/":
        return "login"
    return normalized.lstrip("/")


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def extract_steps_flow(raw_log_path: Path, suffix: str, allowed_pages: Optional[List[str]] = None) -> str:
    """Read a raw log JSON and return a compact steps-flow text string."""
    allowed_set = {
        _normalize_page_for_journey(page)
        for page in (allowed_pages or [])
        if page is not None
    }
    raw = json.loads(raw_log_path.read_text(encoding="utf-8"))
    events: List[dict] = raw.get("events") or []

    if allowed_set:
        events = [
            e for e in events
            if _normalize_page_for_journey(e.get("url", "")) in allowed_set
        ]

    # ---- Pre-process events ------------------------------------------------
    # 1) Drop lifecycle noise
    events = [e for e in events if e.get("type") not in _SKIP_TYPES]
    # 2) Drop static-asset network requests
    events = [
        e for e in events
        if not (e.get("type") == "network_request" and _is_static_asset(e))
    ]
    # 3) Drop page-level GET requests (non-API GETs to the app itself)
    events = [
        e for e in events
        if not (
            e.get("type") == "network_request"
            and (e.get("method") or "").upper() == "GET"
            and not _is_api_call(e)
        )
    ]
    # 4) Collapse keystroke inputs to final values
    events = _collapse_inputs(events)
    # 5) Deduplicate consecutive navigations
    events = _dedup_navigations(events)
    # 6) Deduplicate consecutive identical API calls
    events = _dedup_api_calls(events)

    # ---- Gather per-page metadata ------------------------------------------
    page_meta = _extract_page_field_meta(raw)
    page_display = _extract_display_fields(raw)
    verifications = _extract_verifications(raw)

    # ---- Build steps flow text ---------------------------------------------
    lines: List[str] = []
    feature_name = suffix.replace("_", " ")
    lines.append(f"Feature: {feature_name}")
    lines.append("")

    current_page: Optional[str] = None
    step_num = 0
    emitted_page_meta: set[str] = set()

    def _emit_page_header(path: str) -> None:
        nonlocal current_page
        current_page = path
        meta = page_meta.get(path) or {}
        title = meta.get("title") or ""
        title_part = f" ({title})" if title else ""
        lines.append(f"Page: {path}{title_part}")

        if path not in emitted_page_meta:
            emitted_page_meta.add(path)
            # Field metadata
            fields = meta.get("fields") or {}
            if fields:
                lines.append(f"  Fields: {_field_meta_line(fields)}")
            # Visible text
            display = page_display.get(path) or meta.get("display") or []
            if display:
                summary = _display_text_summary(display)
                if summary:
                    lines.append(f"  Visible text: {summary}")
        lines.append("")

    # Emit initial page header from first event
    if events:
        first_path = _url_path(events[0].get("url", ""))
        _emit_page_header(first_path)

    for evt in events:
        etype = evt.get("type", "")
        evt_path = _url_path(evt.get("url", ""))

        # Detect page change
        if evt_path != current_page and etype == "navigation":
            lines.append("")
            _emit_page_header(evt_path)
            step_num += 1
            lines.append(f"  {step_num}. Navigated to {evt_path}")
            continue

        if etype == "navigation":
            # Same-page navigation, skip
            continue

        if etype == "input":
            step_num += 1
            field = evt.get("fieldName", "?")
            value = evt.get("value", "")
            lines.append(f"  {step_num}. Enter {field}: \"{value}\"")

        elif etype == "click":
            step_num += 1
            text = evt.get("text") or evt.get("label") or "element"
            tag = evt.get("tag", "")
            input_type = evt.get("inputType", "")
            href = evt.get("href", "")
            desc_parts = [f'Click "{text}"']
            if tag:
                desc_parts.append(tag)
            if input_type:
                desc_parts.append(input_type)
            if href:
                desc_parts.append(f"→ {href}")
            lines.append(f"  {step_num}. {' '.join(desc_parts)}")

        elif etype == "select_change":
            # `<select>` change events. `fieldName` may be empty when the
            # element is referenced only by CSS path (see the
            # `TemporaryPermanent` capture in emr_test) — fall back to
            # `label` in that case. `value` carries the selected option.
            step_num += 1
            field = evt.get("fieldName") or evt.get("label") or "?"
            value = evt.get("selectedLabel") or evt.get("value", "")
            lines.append(f'  {step_num}. Select "{value}" in {field} dropdown')

        elif etype == "checkbox":
            # Checkbox toggle events. codegen labels these as
            # `checkbox_<fieldName>`; strip the prefix when we fall back.
            # `value` is the string `"checked"` / `"unchecked"`.
            step_num += 1
            field = evt.get("fieldName") or evt.get("label") or "?"
            if field.startswith("checkbox_"):
                field = field[len("checkbox_"):]
            raw_val = (evt.get("value") or "").strip().lower()
            verb = "Uncheck" if raw_val in ("unchecked", "false", "0", "off") else "Check"
            lines.append(f"  {step_num}. {verb} {field}")

        elif etype == "radio":
            # Radio events frequently carry the useless `fieldName="radio"`
            # placeholder; prefer `label` (codegen format `radio_<group>`)
            # or the selected `value` to describe the choice meaningfully.
            step_num += 1
            field = evt.get("fieldName") or ""
            if not field or field == "radio":
                field = evt.get("label") or ""
                if field.startswith("radio_"):
                    field = field[len("radio_"):]
            value = evt.get("selectedLabel") or evt.get("value", "")
            if field and field.lower() not in (value.lower(), "radio"):
                lines.append(f'  {step_num}. Choose "{value}" in {field} radio group')
            else:
                lines.append(f'  {step_num}. Choose "{value}" radio')

        elif etype == "form_submit":
            step_num += 1
            form_name = evt.get("formName") or ""
            btn = evt.get("submitButton") or {}
            btn_text = btn.get("text") or ""
            desc = "Form submit"
            if btn_text:
                desc += f' via "{btn_text}"'
            if form_name:
                desc += f" (form: {form_name})"
            lines.append(f"  {step_num}. {desc}")

        elif etype == "network_request" and _is_api_call(evt):
            step_num += 1
            method = evt.get("method", "?")
            req_url = evt.get("requestUrl", "")
            # Show just the path portion of the API URL
            api_path = _url_path(req_url)
            lines.append(f"  {step_num}. API: {method} {api_path}")

        elif etype == "dialog":
            step_num += 1
            msg = evt.get("message", "")
            lines.append(f"  {step_num}. Dialog: \"{msg}\"")

        elif etype == "human_mark":
            step_num += 1
            mark = evt.get("mark") or {}
            label = mark.get("label") or mark.get("value") or "verification"
            lines.append(f"  {step_num}. Verify: \"{label}\"")

        elif etype == "select_change":
            step_num += 1
            field = evt.get("fieldName") or evt.get("label") or "dropdown"
            selected = evt.get("selectedText") or evt.get("value") or "?"
            lines.append(f'  {step_num}. Select {field}: "{selected}"')

        elif etype == "checkbox":
            step_num += 1
            field = evt.get("fieldName") or "checkbox"
            value = (evt.get("value") or "").lower()
            action = "Check" if value == "checked" else "Uncheck"
            lines.append(f'  {step_num}. {action} "{field}"')

        elif etype == "radio":
            step_num += 1
            group = evt.get("fieldName") or evt.get("groupLabel") or "radio"
            selected = evt.get("selectedLabel") or evt.get("value") or "?"
            lines.append(f'  {step_num}. Select radio {group}: "{selected}"')

        elif etype == "hover":
            step_num += 1
            text = evt.get("text") or "element"
            lines.append(f'  {step_num}. Hover over "{text}"')

    # Append global verifications not already in events
    if verifications:
        lines.append("")
        lines.append("Verifications:")
        for v in verifications:
            label = v.get("label") or v.get("value") or ""
            url = _url_path(v.get("url", ""))
            if label:
                lines.append(f"  - \"{label}\" on {url}")

    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Auto-discovery
# ---------------------------------------------------------------------------

def discover_raw_log(project: Path, suffix: str) -> Optional[Path]:
    """Find the raw log JSON for a given scenario suffix."""
    p = project / "raw_logs" / f"app_json_{suffix}.json"
    return p if p.exists() else None


def get_steps_flow(project: Path, suffix: str, raw_log_override: Optional[str] = None) -> Optional[str]:
    """High-level helper: discover raw log, extract steps flow, return text.
    Returns None if no raw log found."""
    """
    if raw_log_override:
        p = Path(raw_log_override)
    else:
        p = discover_raw_log(project, suffix)
    if not p or not p.exists():
        return None
    return extract_steps_flow(p, suffix)
    """

    if raw_log_override:
        raw_path = Path(raw_log_override)
    else:
        raw_path = discover_raw_log(project, suffix)

    if not raw_path or not raw_path.exists():
        return None

    raw_logs = load_raw_logs(project, suffix, raw_log_override)

    events = parse_events(raw_logs)

    graph, pages, full_journey = build_navigation_graph(events)

    start_nodes = [pages[0]] if pages else []

    journeys = extract_journeys(graph, start_nodes, full_journey)
    # print(f"Extracted {len(journeys)} unique journeys from navigation graph")
    # print("Sample journeys:")
    # for j in journeys[:5]:
    #     print("  - " + " -> ".join(j))

    scenario_file = os.path.join(project, "functional", "scenarios", f"scenario_{suffix}.txt")

    best_journey = select_best_journey(journeys, scenario_file)
    #print(f"Selected best journey with {len(best_journey)} pages: {best_journey}")

    return extract_steps_flow(raw_path, suffix, allowed_pages=best_journey)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(
        description="Extract a compact steps flow from raw browser event logs."
    )
    ap.add_argument("--project", required=True, help="Project directory (e.g. demo_app)")
    ap.add_argument("--scenario-suffix", required=True, help="Scenario suffix (e.g. LoginToApp)")
    ap.add_argument("--raw-log", required=False, help="Explicit path to raw log JSON (auto-discovered if omitted)")
    ap.add_argument("--output", required=False, help="Write output to file instead of stdout")
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    flow = get_steps_flow(project, suffix, raw_log_override=args.raw_log)
    if flow is None:
        print(f"❌ No raw log found for {suffix} in {project}/raw_logs/")
        raise SystemExit(1)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(flow, encoding="utf-8")
        print(f"✅ Wrote steps flow to {out_path}")
    else:
        print(flow)


if __name__ == "__main__":
    main()
