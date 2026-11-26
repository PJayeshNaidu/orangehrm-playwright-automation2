from __future__ import annotations

"""Generate OCR summary for scenario screenshots.

Given a project and scenario suffix, this script:
- Reads <project>/raw_logs/app_json_<suffix>.json (unified recorder output)
- Looks for screenshots under <project>/raw_logs/app_json_<suffix>_screens/
- Runs OCR on each screenshot
- Writes <project>/raw_logs/screens_ocr_<suffix>.json as an array of entries
  with fields compatible with screen_shot_review.md prompts.

Usage:
  python -m src.generate_screens_ocr --project banking_app --scenario-suffix s002
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


def _load_events(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        print(f"❌ JSON event log not found: {path}", file=sys.stderr)
        sys.exit(2)
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except Exception as exc:
        print(f"❌ Failed to parse JSON event log {path}: {exc}", file=sys.stderr)
        sys.exit(2)

    if isinstance(data, dict):
        events = data.get("events") or data.get("logs") or []
    elif isinstance(data, list):
        events = data
    else:
        events = []

    if not isinstance(events, list):
        print(f"❌ JSON log {path} does not contain a list of events", file=sys.stderr)
        sys.exit(2)

    return [ev for ev in events if isinstance(ev, dict)]


def _group_screens(
    events: List[Dict[str, Any]], raw_logs_dir: Path, screens_dir: Path
) -> Dict[str, Dict[str, Any]]:
    """Return mapping of relative screenshot path -> metadata.

    Each value contains:
      - path: absolute Path to image
      - event_types: set of event.type values associated with this screenshot
    """
    index: Dict[str, Dict[str, Any]] = {}

    for ev in events:
        snap_rel = ev.get("screenshot")
        if not snap_rel:
            continue
        img = raw_logs_dir / snap_rel
        if not img.exists():
            continue
        key = str(snap_rel).replace("\\", "/")
        entry = index.setdefault(key, {"path": img, "event_types": set()})
        ev_type = (ev.get("type") or "").lower()
        if ev_type:
            entry["event_types"].add(ev_type)

    # Also include any images in the screens directory that may not be referenced explicitly
    if screens_dir.exists():
        for pattern in ("*.png", "*.jpg", "*.jpeg", "*.tif", "*.tiff", "*.bmp"):
            for img in screens_dir.glob(pattern):
                rel = str(img.relative_to(raw_logs_dir)).replace("\\", "/")
                index.setdefault(rel, {"path": img, "event_types": set()})

    return index


def _ensure_ocr_libs():
    try:
        from PIL import Image  # type: ignore
        import pytesseract  # type: ignore
    except ImportError:
        print(
            "❌ Image OCR requires 'pytesseract' and 'Pillow'. "
            "Install with: pip install pytesseract Pillow\n"
            "Also install Tesseract OCR: https://github.com/tesseract-ocr/tesseract",
            file=sys.stderr,
        )
        sys.exit(2)
    return Image, pytesseract


def _extract_ocr(
    image_path: Path, Image: Any, pytesseract: Any
) -> Dict[str, Any]:
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
    except Exception as exc:  # pragma: no cover - defensive
        return {
            "text": "",
            "primaryHeadings": [],
            "breadcrumbs": [],
            "errorBanners": [f"OCR error: {exc}"],
            "wizardStep": None,
            "pageNameCandidates": [],
        }

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    primary = lines[:3]

    breadcrumbs = [
        ln
        for ln in lines
        if (" > " in ln) or (" / " in ln) or ("»" in ln)
    ]

    err_re = re.compile(r"(error|failed|invalid|insufficient|warning|alert)", re.IGNORECASE)
    error_banners = [ln for ln in lines if err_re.search(ln)]

    wizard_step = None
    for ln in lines:
        if re.search(r"step\s*\d+.*of\s*\d+", ln, re.IGNORECASE):
            wizard_step = ln
            break

    tokens: List[str] = []
    for heading in primary:
        for t in re.split(r"[^A-Za-z0-9]+", heading):
            if len(t) >= 3 and t[0].isupper():
                tokens.append(t)
    page_candidates = sorted({t for t in tokens})

    return {
        "text": text,
        "primaryHeadings": primary,
        "breadcrumbs": breadcrumbs,
        "errorBanners": error_banners,
        "wizardStep": wizard_step,
        "pageNameCandidates": page_candidates,
    }


def run(project: str, scenario_suffix: str, overwrite: bool = False) -> None:
    project_root = Path(project).resolve()
    raw_logs = project_root / "raw_logs"
    raw_json = raw_logs / f"app_json_{scenario_suffix}.json"
    screens_dir = raw_logs / f"app_json_{scenario_suffix}_screens"
    out_file = raw_logs / f"screens_ocr_{scenario_suffix}.json"

    if out_file.exists() and not overwrite:
        print(
            f"❌ {out_file} already exists. Use --overwrite to regenerate.",
            file=sys.stderr,
        )
        sys.exit(1)

    events = _load_events(raw_json)
    groups = _group_screens(events, raw_logs, screens_dir)
    if not groups:
        print("⚠️  No screenshots found to process.", file=sys.stderr)

    Image, pytesseract = _ensure_ocr_libs()

    results: List[Dict[str, Any]] = []
    for rel, meta in sorted(groups.items()):
        ocr = _extract_ocr(meta["path"], Image, pytesseract)
        event_types = {t for t in meta.get("event_types", set())}
        is_modal = any(t in {"modal", "dialog"} for t in event_types)
        results.append(
            {
                "file": rel,
                "pageNameCandidates": ocr.get("pageNameCandidates", []),
                "primaryHeadings": ocr.get("primaryHeadings", []),
                "breadcrumbs": ocr.get("breadcrumbs", []),
                "errorBanners": ocr.get("errorBanners", []),
                "wizardStep": ocr.get("wizardStep"),
                "isModal": bool(is_modal),
                "rawText": ocr.get("text", ""),
            }
        )

    raw_logs.mkdir(parents=True, exist_ok=True)
    payload = {
        "project": project_root.name,
        "scenario": scenario_suffix,
        "generatedAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "screens": results,
    }
    out_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"✅ Wrote OCR summary for {len(results)} screenshots to {out_file}")


def main(argv: List[str] | None = None) -> None:
    ap = argparse.ArgumentParser(
        description="Generate screens_ocr_<suffix>.json from app_json_<suffix>.json and screenshots.",
    )
    ap.add_argument("--project", required=True, help="Project root directory (e.g., banking_app)")
    ap.add_argument(
        "--scenario-suffix",
        required=True,
        help="Scenario suffix, e.g., s001 or s002",
    )
    ap.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing screens_ocr_<suffix>.json if present",
    )
    args = ap.parse_args(argv)

    run(args.project, args.scenario_suffix, overwrite=args.overwrite)


if __name__ == "__main__":  # pragma: no cover - CLI entry
    main()

