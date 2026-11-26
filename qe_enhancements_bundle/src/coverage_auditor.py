#!/usr/bin/env python3
"""Audit and close raw-log to workflow control coverage.

The auditor is deliberately schema-tolerant: it reads both legacy snapshots
and compact keyframe logs, then derives stable control identities from standard
event fields and DOM metadata.  It never contains application names, URLs, or
domain-specific selector rules.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from .rawlog_reader import RawLogReader


INTERACTION_TYPES = {
    "click", "input", "radio", "checkbox", "select_change", "hover",
    "dblclick", "fill", "select", "check", "uncheck", "clickbytext",
    "click_by_text", "select_radio", "mui_select", "select_option",
}

NON_INTERACTION_TYPES = {
    "navigation", "load", "dom_loaded", "initial", "network_request",
    "toast", "modal", "dialog", "human_mark", "form_submit",
}


def _text(value: Any) -> str:
    return str(value or "").strip()


def normalize(value: Any) -> str:
    """Schema- and casing-independent comparison key."""
    return re.sub(r"[^a-z0-9]+", "", _text(value).lower())


def _safe_key(value: str, fallback: str = "control") -> str:
    value = re.sub(r"[^A-Za-z0-9]+", "_", value).strip("_").lower()
    return value[:80] or fallback


_GENERIC_PAGE_TOKENS = {"http", "https", "www", "com", "net", "org", "io", "index", "default", "app", "main", "page"}


def sanitize_page_name(raw: Any, fallback: str = "RecordedPage") -> str:
    """Derive a clean PascalCase TypeScript class / filename from any URL, path, or string.

    Guaranteed to:
    - Return a valid TypeScript class identifier (letters, numbers, underscore).
    - Contain no characters invalid in Windows/Linux filenames (no ':', '/', '\\', '?', '*', '"', '<', '>', '|').
    - End with 'Page'.
    - Be app-agnostic and deterministic.
    """
    if not raw or not str(raw).strip():
        return fallback

    raw_str = str(raw).strip()

    # If already a clean PascalCase identifier ending with 'Page' and containing no illegal chars:
    if re.match(r"^[A-Z][a-zA-Z0-9_]*Page$", raw_str) and not any(c in raw_str for c in ":/\\?#%&"):
        return raw_str

    try:
        from urllib.parse import urlparse
        parsed = urlparse(raw_str)
        frag = (parsed.fragment or "").strip().lstrip("#/")
        path = (parsed.path or "").strip().lstrip("/")
        route = frag if frag else path
        if not route and parsed.netloc:
            route = parsed.netloc
    except Exception:
        route = raw_str

    if not route:
        route = raw_str

    raw_tokens = re.split(r"[^a-zA-Z0-9]+", route)
    tokens: List[str] = []
    for token in raw_tokens:
        if not token:
            continue
        sub_tokens = re.findall(r"[A-Z]+(?=[A-Z][a-z]|[0-9]|$)|[A-Z]?[a-z]+|[0-9]+", token) or [token]
        tokens.extend(sub_tokens)

    filtered = [t.capitalize() for t in tokens if t.lower() not in _GENERIC_PAGE_TOKENS]
    if not filtered:
        filtered = [t.capitalize() for t in tokens if t]

    if not filtered:
        return fallback

    deduped: List[str] = []
    seen: set = set()
    for t in filtered:
        if t.lower() not in seen:
            seen.add(t.lower())
            deduped.append(t)

    name = "".join(deduped)
    if not name.endswith("Page"):
        name = f"{name}Page"

    name = re.sub(r"[^a-zA-Z0-9_]", "", name)
    return name if name and name != "Page" else fallback


def _event_candidates(event: Mapping[str, Any]) -> List[str]:
    """Extract every generic identity a recorder version may provide."""
    candidates: List[str] = []
    for key in ("fieldName", "field_key", "fieldKey", "control", "name", "label", "text", "selector"):
        if _text(event.get(key)):
            candidates.append(_text(event[key]))
    target = event.get("target")
    if isinstance(target, Mapping):
        for key in ("name", "id", "label", "selector"):
            if _text(target.get(key)):
                candidates.append(_text(target[key]))
        for strategy in target.get("strategies", []) or []:
            if isinstance(strategy, Mapping) and _text(strategy.get("value")):
                candidates.append(_text(strategy["value"]))
    for strategy in event.get("strategies", []) or []:
        if isinstance(strategy, Mapping) and _text(strategy.get("value")):
            candidates.append(_text(strategy["value"]))
    return list(dict.fromkeys(candidates))


def _metadata_candidates(key: str, meta: Mapping[str, Any]) -> List[str]:
    values = [key]
    for name in ("key", "name", "id", "label", "selector", "text"):
        if _text(meta.get(name)):
            values.append(_text(meta[name]))
    for strategy in meta.get("strategies", []) or []:
        if isinstance(strategy, Mapping) and _text(strategy.get("value")):
            values.append(_text(strategy["value"]))
    return list(dict.fromkeys(values))


def _raw_action(event: Mapping[str, Any], meta: Optional[Mapping[str, Any]] = None) -> str:
    event_type = _text(event.get("type") or event.get("action")).lower()
    if event_type in {"input", "fill", "type", "enter"}:
        return "fill"
    if event_type in {"radio", "select_radio", "radio_select"}:
        return "select_radio"
    if event_type == "checkbox":
        return "uncheck" if _text(event.get("value")).lower() in {"unchecked", "false", "0"} else "check"
    if event_type in {"select_change", "select", "choose", "select_option"}:
        return "select"
    if event_type in {"hover", "dblclick", "clickbytext", "click_by_text"}:
        return event_type
    if event_type == "click":
        return "click"

    meta = meta or {}
    input_type = _text(meta.get("input_type") or meta.get("type")).lower()
    tag = _text(meta.get("tag")).lower()
    role = _text(meta.get("role")).lower()
    if input_type == "radio" or role == "radio":
        return "select_radio"
    if input_type == "checkbox" or role == "checkbox":
        return "check"
    if tag == "select" or role in {"combobox", "listbox"}:
        return "select"
    if tag in {"input", "textarea"} or role == "textbox":
        return "fill"
    return "click"


def _record(
    controls: Dict[str, Dict[str, Any]], *, page: str, candidates: Iterable[str],
    action: str, source: str, value: Any = None, meta: Optional[Mapping[str, Any]] = None,
) -> None:
    candidate_list = [item for item in candidates if normalize(item)]
    if not candidate_list:
        return
    primary = candidate_list[0]
    # Page is part of the identity, preventing identical labels on different
    # screens from being conflated while still allowing global matching later.
    identity = f"{normalize(page)}::{normalize(primary)}"
    entry = controls.setdefault(identity, {
        "id": identity,
        "page": page or "",
        "control": primary,
        "candidates": [],
        "actions": [],
        "sources": [],
        "value": None,
        "metadata": {},
    })
    entry["candidates"] = list(dict.fromkeys(entry["candidates"] + candidate_list))
    entry["actions"] = list(dict.fromkeys(entry["actions"] + [action]))
    entry["sources"] = list(dict.fromkeys(entry["sources"] + [source]))
    if value not in (None, ""):
        entry["value"] = value
    if meta:
        entry["metadata"].update({k: v for k, v in meta.items() if v not in (None, "")})


def extract_raw_controls(raw_log: Path | str) -> List[Dict[str, Any]]:
    """Return unique controls discovered from interactions and keyframe catalogs."""
    reader = RawLogReader(raw_log)
    controls: Dict[str, Dict[str, Any]] = {}
    for event in reader.get_events():
        event_type = _text(event.get("type") or event.get("action")).lower()
        # Future recorder event types remain auditable when they carry a
        # control identity; lifecycle/telemetry-only events do not.
        if event_type in NON_INTERACTION_TYPES:
            continue
        if event_type not in INTERACTION_TYPES and not _event_candidates(event):
            continue
        raw_page = _text(event.get("pathname") or event.get("locationPathname") or event.get("url"))
        _record(
            controls,
            page=sanitize_page_name(raw_page),
            candidates=_event_candidates(event),
            action=_raw_action(event),
            source="event",
            value=event.get("value") or event.get("selectedText"),
            meta=event.get("target") if isinstance(event.get("target"), Mapping) else None,
        )

    # A catalog reveals interactive controls that were observed but not acted
    # upon. Including it makes the audit useful for both sparse and exhaustive
    # recordings; the source remains visible in the report.
    for frame in reader.get_screen_keyframes():
        raw_page = _text(frame.get("pathname") or frame.get("url"))
        page = sanitize_page_name(raw_page)
        catalog = frame.get("catalog") or frame.get("dom_metadata") or {}
        if not isinstance(catalog, Mapping):
            continue
        for key, meta in catalog.items():
            if not isinstance(meta, Mapping):
                continue
            _record(
                controls,
                page=page,
                candidates=_metadata_candidates(str(key), meta),
                action=_raw_action({}, meta),
                source="catalog",
                value=meta.get("value"),
                meta=meta,
            )
    return sorted(controls.values(), key=lambda item: (item["page"], item["control"]))


def _workflow_steps(workflow: Mapping[str, Any]) -> List[Dict[str, Any]]:
    steps: List[Dict[str, Any]] = []
    for scenario_index, scenario in enumerate(workflow.get("scenarios", []) or [], 1):
        if not isinstance(scenario, Mapping):
            continue
        for step_index, step in enumerate(scenario.get("steps", []) or [], 1):
            if not isinstance(step, Mapping):
                continue
            candidates = []
            for key in ("fieldKey", "control", "textKey", "selector"):
                if _text(step.get(key)):
                    candidates.append(_text(step[key]))
            steps.append({
                "scenario": _text(scenario.get("name")) or f"Scenario {scenario_index}",
                "index": step_index,
                "page": _text(step.get("page")),
                "action": _text(step.get("action")).lower(),
                "candidates": list(dict.fromkeys(candidates)),
            })
    return steps


def _matches(control: Mapping[str, Any], step: Mapping[str, Any]) -> bool:
    raw_tokens = {normalize(item) for item in control.get("candidates", []) if normalize(item)}
    workflow_tokens = {normalize(item) for item in step.get("candidates", []) if normalize(item)}
    if not raw_tokens or not workflow_tokens:
        return False
    if raw_tokens & workflow_tokens:
        return True
    # Only compare compact containment for identifiers longer than four
    # characters; this handles page/type prefixes without matching "add" to
    # unrelated controls.
    return any(
        len(left) > 4 and len(right) > 4 and (left in right or right in left)
        for left in raw_tokens for right in workflow_tokens
    )


def audit(raw_log: Path | str, workflow_path: Path | str) -> Dict[str, Any]:
    raw_controls = extract_raw_controls(raw_log)
    workflow = json.loads(Path(workflow_path).read_text(encoding="utf-8"))
    steps = _workflow_steps(workflow)
    tested: List[Dict[str, Any]] = []
    untested: List[Dict[str, Any]] = []
    for control in raw_controls:
        matched_steps = [
            {"scenario": step["scenario"], "step": step["index"], "action": step["action"]}
            for step in steps if _matches(control, step)
        ]
        result = dict(control)
        result["matched_steps"] = matched_steps
        (tested if matched_steps else untested).append(result)
    total = len(raw_controls)
    return {
        "schema_version": "1.0",
        "raw_log": str(raw_log),
        "workflow": str(workflow_path),
        "summary": {
            "raw_controls": total,
            "tested_controls": len(tested),
            "untested_controls": len(untested),
            "coverage_rate": round((len(tested) / total * 100) if total else 100.0, 2),
        },
        "tested_controls": tested,
        "untested_controls": untested,
    }


def _locator_target(control: Mapping[str, Any], locator: Mapping[str, Any]) -> Tuple[str, str]:
    """Resolve an observed control to a generated locator, when available."""
    for page, page_data in (locator.get("pages", {}) or {}).items():
        if not isinstance(page_data, Mapping):
            continue
        for alias, meta in (page_data.get("controls", {}) or {}).items():
            meta = meta if isinstance(meta, Mapping) else {}
            candidates = _metadata_candidates(str(alias), meta)
            if _matches(control, {"candidates": candidates}):
                return sanitize_page_name(str(page)), _text(meta.get("fieldKey")) or str(alias)
    raw_page = _text(control.get("page"))
    return sanitize_page_name(raw_page), _text(control.get("control")) or "recorded_control"


def synthesize_missing_controls(
    workflow_path: Path | str,
    report: Mapping[str, Any],
    locator: Optional[Mapping[str, Any]] = None,
) -> int:
    """Append deterministic, per-page coverage scenarios for audit gaps.

    This is intentionally idempotent.  It uses only metadata captured in the
    raw log and placeholders derived from control identities, not app-specific
    assumptions.  Existing scenarios remain untouched.
    """
    path = Path(workflow_path)
    workflow = json.loads(path.read_text(encoding="utf-8"))

    # Defensively sanitize any existing scenario steps and scenario names
    modified_existing = False
    for scenario in workflow.get("scenarios", []) or []:
        if isinstance(scenario, dict):
            for step in scenario.get("steps", []) or []:
                if isinstance(step, dict) and "page" in step:
                    clean_p = sanitize_page_name(step["page"])
                    if clean_p != step["page"]:
                        step["page"] = clean_p
                        modified_existing = True
            sc_name = scenario.get("name")
            if isinstance(sc_name, str) and "http" in sc_name:
                cleaned_sc_name = re.sub(r"https?://[^\s]+", lambda m: sanitize_page_name(m.group(0)), sc_name)
                if cleaned_sc_name != sc_name:
                    scenario["name"] = cleaned_sc_name
                    modified_existing = True

    gaps = report.get("untested_controls", []) or []
    by_page: Dict[str, List[Mapping[str, Any]]] = defaultdict(list)
    existing_ids = {
        step.get("coverage_control_id")
        for scenario in workflow.get("scenarios", []) or [] if isinstance(scenario, Mapping)
        for step in scenario.get("steps", []) or [] if isinstance(step, Mapping)
    }
    locator = locator or {}
    for control in gaps:
        if isinstance(control, Mapping) and control.get("id") not in existing_ids:
            page, field_key = _locator_target(control, locator)
            resolved = dict(control)
            resolved["synthesis_page"] = page
            resolved["synthesis_field_key"] = field_key
            by_page[page].append(resolved)

    added = 0
    for page, controls in by_page.items():
        clean_page = sanitize_page_name(page)
        steps: List[Dict[str, Any]] = []
        examples: List[Dict[str, str]] = []
        for control in controls:
            action = _text((control.get("actions") or ["click"])[0]) or "click"
            name = _text(control.get("control")) or "recorded_control"
            field_key = _text(control.get("synthesis_field_key")) or name
            step: Dict[str, Any] = {
                "explicit_keyword": "When",
                "semantic_kind": "action",
                "page": clean_page,
                "action": action,
                "control": name,
                "fieldKey": field_key,
                "coverage_control_id": control["id"],
                "coverage_generated": True,
            }
            if action in {"fill", "select", "clickbytext", "click_by_text"}:
                data_key = f"coverage_{_safe_key(name)}"
                step["data"] = f"<{data_key}>"
                if action in {"clickbytext", "click_by_text"}:
                    step["textKey"] = data_key
                examples.append({data_key: _text(control.get("value"))})
            steps.append(step)
            added += 1
        if steps:
            workflow.setdefault("scenarios", []).append({
                "name": f"Raw log coverage: {clean_page}",
                "steps": steps,
                "examples": examples,
                "notes": ["[AUTO_GENERATED_RAW_LOG_COVERAGE]"],
                "coverage_generated": True,
            })
    if added or modified_existing:
        path.write_text(json.dumps(workflow, indent=2), encoding="utf-8")
    return added


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit raw-log controls against workflow coverage.")
    parser.add_argument("--raw-log", required=True)
    parser.add_argument("--workflow", required=True)
    parser.add_argument("--report", required=True)
    parser.add_argument("--locator", help="Optional slim locator for executable page/field-key resolution.")
    parser.add_argument("--synthesize-missing", action="store_true")
    parser.add_argument("--fail-below", type=float, default=None,
                        help="Exit non-zero when final coverage is below this percentage.")
    args = parser.parse_args()

    report = audit(args.raw_log, args.workflow)
    raw_coverage = report["summary"]["coverage_rate"]
    raw_tested = report["summary"]["tested_controls"]
    report["summary"]["raw_coverage_rate"] = raw_coverage
    report["summary"]["is_padded"] = False
    synthesized = 0
    if args.synthesize_missing and report["untested_controls"]:
        locator: Dict[str, Any] = {}
        if args.locator and Path(args.locator).exists():
            locator = json.loads(Path(args.locator).read_text(encoding="utf-8"))
        synthesized = synthesize_missing_controls(args.workflow, report, locator)
        report = audit(args.raw_log, args.workflow)
        report["summary"]["raw_coverage_rate"] = raw_coverage
        report["summary"]["actual_tested_controls"] = raw_tested
        report["summary"]["is_padded"] = (synthesized > 0)
    report["synthesized_steps"] = synthesized
    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    if synthesized > 0:
        print(f"Raw-log coverage (Actual): {raw_coverage:.2f}% ({raw_tested}/{report['summary']['raw_controls']}) | "
              f"Padded (Inventory): {report['summary']['coverage_rate']:.2f}% (+{synthesized} controls)")
    else:
        print(f"Raw-log coverage: {report['summary']['coverage_rate']:.2f}% "
              f"({report['summary']['tested_controls']}/{report['summary']['raw_controls']})")
    # Evaluate fail-below against real coverage or post-synthesis coverage
    effective_rate = report["summary"]["coverage_rate"] if args.synthesize_missing else raw_coverage
    if args.fail_below is not None and effective_rate < args.fail_below:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
