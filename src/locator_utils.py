"""
locator_utils.py
Common utilities for navigation_locator.json:
- Schema validation (lightweight, no external deps)
- Merge with stats
"""
from typing import Dict, Tuple, List, Any
from copy import deepcopy


def validate_locator(locator: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Validate minimal schema of navigation_locator.json.

    Expected structure:
    {
      "pages": {
        "SomePage": {
          "controls": {
            "alias": {"type": str, "locator": str, "status": str?}
          },
          "nextPage": str | None
        }
      }
    }
    """
    errors: List[str] = []
    if not isinstance(locator, dict):
        return False, ["Top-level object must be a JSON object"]

    pages = locator.get("pages")
    if not isinstance(pages, dict):
        errors.append("'pages' must be an object mapping pageName -> pageData")
        return False, errors

    for page_name, page_data in pages.items():
        if not isinstance(page_name, str) or not page_name:
            errors.append("Page name keys must be non-empty strings")
        if not isinstance(page_data, dict):
            errors.append(f"Page '{page_name}' must map to an object")
            continue

        controls = page_data.get("controls", {})
        if not isinstance(controls, dict):
            errors.append(f"Page '{page_name}': 'controls' must be an object")
        next_page = page_data.get("nextPage", None)
        if next_page is not None and not isinstance(next_page, str):
            errors.append(f"Page '{page_name}': 'nextPage' must be string or null")

        for alias, meta in controls.items():
            if not isinstance(alias, str) or not alias:
                errors.append(f"Page '{page_name}': control alias keys must be non-empty strings")
                continue
            if not isinstance(meta, dict):
                errors.append(f"Page '{page_name}', control '{alias}': value must be an object")
                continue
            t = meta.get("type")
            loc = meta.get("locator")
            if not isinstance(t, str) or not t:
                errors.append(f"Page '{page_name}', control '{alias}': 'type' must be a non-empty string")
            if not isinstance(loc, str):
                errors.append(f"Page '{page_name}', control '{alias}': 'locator' must be a string")
            status = meta.get("status", None)
            if status is not None and not isinstance(status, str):
                errors.append(f"Page '{page_name}', control '{alias}': 'status' must be a string if present")

    return (len(errors) == 0), errors


def merge_with_stats(existing: Dict[str, Any], incoming: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, int]]:
    """Merge incoming locator into existing and compute stats.

    Stats keys:
      - pages_added, pages_updated
      - controls_added, controls_updated, controls_unchanged
      - controls_skipped_generic - controls skipped due to overly generic selectors
    """
    merged = deepcopy(existing) if existing else {"pages": {}}
    stats = {
        "pages_added": 0,
        "pages_updated": 0,
        "controls_added": 0,
        "controls_updated": 0,
        "controls_unchanged": 0,
        "controls_skipped_generic": 0,
    }
    
    # List of overly generic selectors that should be skipped/removed
    GENERIC_SELECTORS = {"input", "button", "div", "span", "a", "select", "textarea"}

    in_pages = (incoming or {}).get("pages", {})
    out_pages = merged.setdefault("pages", {})

    for page_name, in_page in in_pages.items():
        in_controls = in_page.get("controls", {})
        if page_name not in out_pages:
            # new page
            out_pages[page_name] = {
                "controls": {},
                "nextPage": in_page.get("nextPage"),
            }
            # copy waitFor if present on new page
            if in_page.get("waitFor"):
                out_pages[page_name]["waitFor"] = in_page["waitFor"]
            # copy path if present on new page
            if in_page.get("path"):
                out_pages[page_name]["path"] = in_page["path"]
            # copy transitions if present on new page
            if in_page.get("transitions"):
                out_pages[page_name]["transitions"] = list(in_page["transitions"])
            stats["pages_added"] += 1
        else:
            stats["pages_updated"] += 1
            # bring over waitFor if provided, but do not overwrite an existing non-null
            incoming_waitFor = in_page.get("waitFor")
            if incoming_waitFor is not None and out_pages[page_name].get("waitFor") is None:
                out_pages[page_name]["waitFor"] = incoming_waitFor

        out_controls = out_pages[page_name].setdefault("controls", {})

        for alias, meta in in_controls.items():
            # Skip controls with overly generic selectors
            locator_val = meta.get("locator", "").strip().lower()
            if locator_val in GENERIC_SELECTORS:
                print(f"      ⚠️  [locator_utils] Skipping control '{alias}' with generic selector '{locator_val}'")
                stats["controls_skipped_generic"] += 1
                continue
                
            if alias not in out_controls:
                out_controls[alias] = meta
                stats["controls_added"] += 1
            else:
                # compare shallow equality for unchanged vs updated
                if _controls_equal(out_controls[alias], meta):
                    stats["controls_unchanged"] += 1
                else:
                    out_controls[alias] = meta
                    stats["controls_updated"] += 1
        
        # Also clean up existing controls with generic selectors
        aliases_to_remove = []
        for alias, meta in out_controls.items():
            locator_val = meta.get("locator", "").strip().lower()
            if locator_val in GENERIC_SELECTORS:
                print(f"      🧹 [locator_utils] Removing existing control '{alias}' with generic selector '{locator_val}'")
                aliases_to_remove.append(alias)
        for alias in aliases_to_remove:
            del out_controls[alias]
            stats["controls_skipped_generic"] += 1

        # bring over nextPage if provided, but do not overwrite an existing non-null
        incoming_next = in_page.get("nextPage")
        if incoming_next is not None and out_pages[page_name].get("nextPage") is None:
            out_pages[page_name]["nextPage"] = incoming_next

        # merge transitions (append unique by (to, via) pair)
        in_transitions = in_page.get("transitions") or []
        if in_transitions:
            out_transitions = out_pages[page_name].setdefault("transitions", [])
            existing_pairs = {(t.get("to"), t.get("via")) for t in out_transitions}
            for t in in_transitions:
                key = (t.get("to"), t.get("via"))
                if key not in existing_pairs:
                    out_transitions.append(t)
                    existing_pairs.add(key)

    return merged, stats


def _controls_equal(a: Dict[str, Any], b: Dict[str, Any]) -> bool:
    """Compare controls on core fields only."""
    return (
        a.get("type") == b.get("type") and
        a.get("locator") == b.get("locator") and
        a.get("status") == b.get("status")
    )



# --- Changelog and backup utilities ---
from pathlib import Path
from datetime import datetime
import json
from typing import Optional

def update_changelog(logs_dir: Path, entry: dict, filename: str = "navigation_locator_changelog.json") -> Path:
    """Append a changelog entry under logs_dir/filename and return its path.
    The function will add a timestamp if not present.
    """
    logs_dir = Path(logs_dir)
    logs_dir.mkdir(parents=True, exist_ok=True)
    path = logs_dir / filename
    try:
        existing = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
        if not isinstance(existing, list):
            existing = []
    except Exception:
        existing = []
    if "timestamp" not in entry:
        entry["timestamp"] = datetime.utcnow().isoformat() + "Z"
    existing.append(entry)
    path.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    return path


def backup_previous(locator_path: Path, logs_dir: Path) -> Optional[Path]:
    """Copy current locator JSON to a timestamped file under logs_dir.
    Returns the backup file path or None if source doesn't exist.
    """
    src = Path(locator_path)
    if not src.exists():
        return None
    logs_dir = Path(logs_dir)
    logs_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    # Use canonical name 'navigation_locator' for backups
    backup_name = f"navigation_locator_{ts}.json"
    dst = logs_dir / backup_name
    try:
        content = src.read_text(encoding="utf-8")
        dst.write_text(content, encoding="utf-8")
        return dst
    except Exception:
        return None
