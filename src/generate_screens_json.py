#!/usr/bin/env python3
"""
Enhanced generate_screens_json.py

Consumes:
  • app_json_<scenario>.json (rich Learn Mode output)
  • screens_ocr_*.json (OCR summaries)
  • screenshot files in raw_logs/<scenario>_screens/
  • human markings inside app_json

Produces:
  • screens.json with a stable enriched screen catalog:
    {
      "screen_name": "...",
      "fields": {
        "<fieldKey>": {
          "selector": "...",
          "label": "...",
          "value": "...",
          "readonly": true/false,
          "mandatory": true/false,
          "type": "text/select/date/... ",
          "ocr_text": "...",
          "display": true/false,
          "user_marked_verification": true/false
        }
      },
      "popups": [...],
      "messages": [...],
      "verification_candidates": [...],
      "screenshot_samples": [...],
      "stable_id": "Screen_ABC123"
    }

BACKWARD COMPATIBILITY:
  • Still merges OCR-based screen candidates (old pipeline)
  • Adds new enriched screen models (new pipeline)
  • Still outputs global screens.json with merged metadata
"""

from __future__ import annotations
import argparse
import json
import logging
from pathlib import Path
from typing import Dict, Any, List, Set, Optional
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import re
import hashlib
from src.rawlog_reader import RawLogReader


# ---------------------------------------------------------------------------
# Utility helpers
# ---------------------------------------------------------------------------

STOPWORDS = {"the","and","of","to","a","in","for","on","with","by","at","from"}

def normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip()).lower()

def tokenize(s: str) -> List[str]:
    return [t for t in re.split(r"[^a-z0-9]+", normalize(s)) if t]

def hash_id(*parts: str, length=6) -> str:
    h = hashlib.sha1("::".join(parts).encode("utf-8")).hexdigest()
    return h[:length].upper()

def stable_screen_id(title: str, header: str) -> str:
    base = "".join(t.capitalize() for t in tokenize(title or header)[:5]) or "Screen"
    return f"{base}_{hash_id(title, header)}"


# ---------------------------------------------------------------------------
# Enriched Field Structure
# ---------------------------------------------------------------------------

@dataclass
class FieldModel:
    selector: Optional[str]
    label: Optional[str]
    value: Optional[str]
    readonly: bool
    mandatory: bool
    type: str
    ocr_text: Optional[str]
    display: bool
    user_marked_verification: bool


@dataclass
class ScreenModel:
    screen_name: str
    stable_id: str
    fields: Dict[str, FieldModel]
    popups: List[Dict[str, Any]]
    messages: List[Dict[str, Any]]
    verification_candidates: List[str]
    screenshot_samples: List[str]


# ---------------------------------------------------------------------------
# OCR ingestion helpers (existing pipeline preserved)
# ---------------------------------------------------------------------------

def extract_ocr_candidates(ocr_file: Path, logger) -> Dict[str, Any]:
    """Return header/body_text/buttons from OCR JSON."""
    try:
        data = json.loads(ocr_file.read_text(encoding="utf-8"))
    except Exception as ex:
        logger.warning(f"Failed OCR load {ocr_file}: {ex}")
        return {}

    if isinstance(data, dict) and "screens" in data:
        screens = data["screens"]
    elif isinstance(data, list):
        screens = data
    else:
        return {}

    final = []
    for s in screens:
        header = s.get("header") or \
                 (s.get("primaryHeadings") or [""])[0] or \
                 (s.get("pageNameCandidates") or [""])[0]
        raw_text = s.get("rawText") or s.get("text") or ""
        screenshot = s.get("file") or s.get("screenshot")

        final.append({
            "header": header,
            "raw_text": raw_text,
            "screenshot": screenshot
        })
    return final


# ---------------------------------------------------------------------------
# Learn Mode ingestion (NEW)
# ---------------------------------------------------------------------------

def load_learn_json(app_json_file: Path, logger) -> Dict[str, Any]:
    """Load enriched Learn JSON (dom_metadata + messages + human_marks)."""
    try:
        return json.loads(app_json_file.read_text(encoding="utf-8"))
    except Exception as ex:
        logger.error(f"Cannot load app_json file {app_json_file}: {ex}")
        return {}


# ---------------------------------------------------------------------------
# Build ScreenModel (NEW)
# ---------------------------------------------------------------------------

def build_screen_from_learn(
    learn: Dict[str, Any], 
    ocr_map: Dict[str, str], 
    logger,
    reader: Optional[RawLogReader] = None,
) -> ScreenModel:
    """
    Merge:
      • dom_metadata (list of dicts per step)
      • display_fields
      • mandatory_fields / readonly_fields
      • inline_errors / popups / messages
      • human_marked_verifications
      • OCR text (mapped to field labels)
    """
    dom_steps = learn.get("dom_metadata", [])
    display_fields_all = learn.get("display_fields", [])
    mandatory_all = learn.get("mandatory_fields", [])
    readonly_all = learn.get("readonly_fields", [])
    popups_all = learn.get("popups", [])
    messages_all = learn.get("messages", [])
    hm_verifications = learn.get("human_marked_verifications", [])
    actions = learn.get("actions", [])

    # Infer screen name from last navigation / last step URL
    last_nav = None
    for e in actions[::-1]:
        if e.get("type") == "navigation":
            last_nav = e.get("url")
            break

    screen_name = last_nav or "UnknownScreen"
    screen_id = stable_screen_id(screen_name, screen_name)

    # Build field models
    field_map: Dict[str, FieldModel] = {}

    # V2 exposes its deduplicated catalog directly.  Keep the old traversal as
    # a fallback for callers that pass only a legacy dictionary.
    combined_dom: Dict[str, Dict[str, Any]] = (
        reader.get_all_unique_controls() if reader else {}
    )
    if not combined_dom:
        for step_dom in dom_steps:
            dm = step_dom.get("dom_metadata", {})
            for k, meta in dm.items():
                combined_dom.setdefault(k, meta)

    # Attach OCR-based labels (matching by label key or substring)
    def match_ocr(label: str) -> Optional[str]:
        if not label:
            return None
        label_n = normalize(label)
        for olabel, otext in ocr_map.items():
            if label_n in normalize(olabel) or normalize(olabel) in label_n:
                return otext
        return None

    # Build final fields
    for key, meta in combined_dom.items():
        label = meta.get("label") or key
        selector = meta.get("selector")
        value = meta.get("value")
        mandatory = meta.get("required", False)
        readonly = meta.get("readonly", False)
        ftype = meta.get("field_type") or meta.get("tag") or "text"
        display = False

        # Display fields from learn
        for d in display_fields_all:
            if d.get("key") == key:
                display = True

        # Human-marked verification
        user_mark = False
        for vm in hm_verifications:
            if vm.get("selector") == selector:
                user_mark = True

        # OCR text match
        ocr_text = match_ocr(label)

        field_map[key] = FieldModel(
            selector=selector,
            label=label,
            value=value,
            readonly=readonly,
            mandatory=mandatory,
            type=ftype,
            ocr_text=ocr_text,
            display=display,
            user_marked_verification=user_mark
        )

    # Messages & popups collected from Learn
    msgs = messages_all or []
    pops = popups_all or []

    # Verification candidates:
    #   - human-marked
    #   - mandatory fields
    #   - readonly fields
    verification_candidates = []
    for k, f in field_map.items():
        if f.user_marked_verification or f.mandatory or f.readonly:
            verification_candidates.append(k)

    # Sample screenshot
    sample_screens = []
    actions_sorted = sorted(actions, key=lambda x: x.get("step", 0))
    for a in actions_sorted:
        if a.get("screenshot"):
            sample_screens.append(a.get("screenshot"))
    sample_screens = sample_screens[:3]  # max 3 samples

    return ScreenModel(
        screen_name=screen_name,
        stable_id=screen_id,
        fields=field_map,
        popups=pops,
        messages=msgs,
        verification_candidates=verification_candidates,
        screenshot_samples=sample_screens
    )


# ---------------------------------------------------------------------------
# OCR Aggregation (NEW + old pipeline combined)
# ---------------------------------------------------------------------------

def collect_ocr_text(ocr_folder: Path, logger) -> Dict[str, str]:
    """
    Build map of label → OCR string.
    Helps merge DOM labels with OCR text.
    """
    ocr_text_map = {}
    for f in ocr_folder.glob("screens_ocr_*.json"):
        cands = extract_ocr_candidates(f, logger)
        if not cands:
            continue
        for c in cands:
            header = c["header"]
            raw = c["raw_text"]
            if header:
                ocr_text_map[header] = raw
    return ocr_text_map


# ---------------------------------------------------------------------------
# MAIN PIPELINE
# ---------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description="Enhanced screens.json generator")
    ap.add_argument("--raw-logs", required=True, help="Folder containing app_json_<scenario>.json + screenshots")
    ap.add_argument("--ocr-folder", required=True, help="Folder containing screens_ocr_*.json")
    ap.add_argument("--output", required=True, help="Output screens.json")
    ap.add_argument("--log-level", default="INFO")
    args = ap.parse_args(argv)

    level = getattr(logging, args.log_level.upper(), logging.INFO)
    logging.basicConfig(level=level, format="[%(levelname)s] %(message)s")
    logger = logging.getLogger("generate_screens_json")

    raw_logs = Path(args.raw_logs)
    ocr_folder = Path(args.ocr_folder)
    app_json_files = list(raw_logs.glob("app_json_*.json"))

    if not app_json_files:
        logger.error("No app_json_<scenario>.json found in raw_logs.")
        return

    ocr_map = collect_ocr_text(ocr_folder, logger)

    screens_out: Dict[str, Any] = {"screens": [], "metadata": {}}

    for app_json_file in app_json_files:
        reader = RawLogReader(app_json_file)
        learn = reader.get_legacy_learn_view()
        if not learn:
            continue

        screen = build_screen_from_learn(learn, ocr_map, logger, reader)
        screens_out["screens"].append({
            "screen_name": screen.screen_name,
            "stable_id": screen.stable_id,
            "fields": {k: asdict(v) for k, v in screen.fields.items()},
            "popups": screen.popups,
            "messages": screen.messages,
            "verification_candidates": screen.verification_candidates,
            "screenshot_samples": screen.screenshot_samples
        })

    screens_out["metadata"] = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_app_json": [str(f) for f in app_json_files],
        "source_ocr_files": [str(f) for f in ocr_folder.glob("screens_ocr_*.json")]
    }

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(screens_out, indent=2), encoding="utf-8")

    print(f"✅ Enhanced screens.json generated at {output}")


if __name__ == "__main__":
    main()
