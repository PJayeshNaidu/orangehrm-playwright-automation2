#!/usr/bin/env python3
"""
Post-process raw_logs JSON files to reduce file size by:
1. Filtering out third-party network requests (analytics, CDN, telemetry)
2. Removing DOM snapshots associated with filtered network requests
3. Deduplicating display_fields by key+selector

Usage:
    python cleanup_raw_logs.py <input_file> [--output <output_file>] [--dry-run]

Examples:
    # Clean a single file (overwrites original)
    python cleanup_raw_logs.py app_json_SingleFundRequest.json

    # Clean and save to a new file
    python cleanup_raw_logs.py app_json_SingleFundRequest.json --output app_json_SingleFundRequest_clean.json

    # Dry run to see stats without modifying
    python cleanup_raw_logs.py app_json_SingleFundRequest.json --dry-run
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple
from urllib.parse import urlparse


# =============================================================================
# CONFIGURATION: Domains to filter out
# =============================================================================

# Third-party analytics, telemetry, and tracking domains
FILTERED_DOMAINS = [
    # Analytics & Tracking
    "google-analytics.com",
    "googletagmanager.com",
    "analytics.google.com",
    "gtm.js",
    
    # Session Recording & Monitoring
    "fullstory.com",
    "nr-data.net",
    "newrelic.com",
    "js-agent.newrelic.com",
    
    # Product Analytics
    "mixpanel.com",
    "mxpnl.com",
    "api-js.mixpanel.com",
    
    # CDN & Static Assets (fonts, bundled JS)
    "gstatic.com",
    "cdnjs.cloudflare.com",
    "cloudfront.net",
    "akamaihd.net",
    "unpkg.com",
    "jsdelivr.net",
    
    # Third-party widgets
    "usersnap.com",
    
    # Font providers
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "use.typekit.net",
    
    # Social
    "facebook.com",
    "twitter.com",
    "linkedin.com",
    
    # Ads
    "doubleclick.net",
    "googlesyndication.com",
]

# Patterns to match in request URLs (for things like telemetry endpoints)
FILTERED_URL_PATTERNS = [
    r"\.woff2?$",  # Font files
    r"\.ttf$",
    r"\.eot$",
    r"\.otf$",
]

# Domains that should NEVER be filtered (your application)
# Add your app domains here to ensure they're always kept
ALLOWED_DOMAINS = [
    "icapitalnetwork.com",
    "localhost",
    "127.0.0.1",
]

# Event types that should KEEP their DOM snapshots
# (user actions that are meaningful for test generation)
MEANINGFUL_EVENT_TYPES = {
    "navigation",
    "initial",
    "click",
    "input",
    "form_submit",
    "human_mark",
    "modal",
    "toast",
    "dialog",
}

# Event types that are useful for locator generation
# (these are processed by codegen_to_json.py and downstream stages)
LOCATOR_USEFUL_EVENT_TYPES = {
    "navigation",
    "initial",
    "click",
    "input",
    "form_submit",
    "select_change",
    "checkbox",
    "radio",
    "hover",
    "human_mark",
    "dialog",
    "modal",
    "toast",
}

# Elements from the Learn Mode recorder UI (not part of the app)
RECORDER_UI_PATTERNS = [
    "learn_panel",
    "learn_mode",
    "__learn_",
    "shift+click",
    "dblclick",
    "rightclick",
    "marking:",
]

# Display field keys/text that are noise (containers with concatenated text)
NOISE_DISPLAY_PATTERNS = [
    # Concatenated field labels (parent containers)
    r"^[a-z_]+[a-z_]+$",  # e.g., "fund_namefund_name"
]

# AG Grid internal elements that are noise (dynamic IDs, hidden pivot zones)
AG_GRID_NOISE_PATTERNS = [
    r"^ag_\d+_input$",       # Row selection checkboxes: ag_595_input, ag_596_input, etc.
    r"^ag-\d+-input$",       # Alternative format
    "row_groups",            # AG Grid pivot row groups drop zone
    "column_labels",         # AG Grid pivot column labels drop zone  
    "ag-column-drop",        # Column drop zones
    "ag-header-cell",        # Header cells (internal)
]


# =============================================================================
# FILTERING LOGIC
# =============================================================================

def is_recorder_ui_element(field: Dict[str, Any]) -> bool:
    """Check if a display field is from the Learn Mode recorder UI."""
    key = (field.get("key") or "").lower()
    text = (field.get("text") or "").lower()
    selector = (field.get("selector") or "").lower()
    
    for pattern in RECORDER_UI_PATTERNS:
        if pattern in key or pattern in text or pattern in selector:
            return True
    
    return False


def is_container_noise(field: Dict[str, Any]) -> bool:
    """
    Check if a display field is a container with concatenated text
    (e.g., parent divs that just aggregate child text).
    """
    key = field.get("key") or ""
    text = field.get("text") or ""
    
    # Check for doubled/repeated text pattern like "Fund NameFund Name"
    # These are typically parent containers
    if len(text) > 10:
        half_len = len(text) // 2
        first_half = text[:half_len].lower().strip()
        second_half = text[half_len:].lower().strip()
        if first_half and first_half == second_half:
            return True
    
    # Check for keys that look like concatenated names
    if key and "_" in key:
        parts = key.split("_")
        # Check for patterns like "fund_namefund_name" 
        # where the key has repeated segments
        for i in range(1, len(parts)):
            first_part = "_".join(parts[:i])
            second_part = "_".join(parts[i:])
            if first_part == second_part:
                return True
    
    return False


def is_ag_grid_noise(field: Dict[str, Any]) -> bool:
    """
    Check if a field is AG Grid internal noise.
    
    Only filters elements that are BOTH:
    1. AG Grid internal elements (dynamic IDs, pivot zones)
    2. Hidden (not visible to user)
    
    This preserves any AG Grid elements the user might have interacted with.
    """
    key = (field.get("key") or "").lower()
    selector = (field.get("selector") or "").lower()
    is_hidden = field.get("hidden") is True or field.get("visible") is False
    
    # Only filter if hidden - preserve visible AG Grid controls
    if not is_hidden:
        return False
    
    # Check key patterns for AG Grid noise
    for pattern in AG_GRID_NOISE_PATTERNS:
        if pattern.startswith("^"):
            # Regex pattern
            if re.match(pattern, key):
                return True
        else:
            # Plain string match
            if pattern in key or pattern in selector:
                return True
    
    # Filter hidden AG Grid internal elements
    if "ag-" in selector:
        if any(x in selector for x in ["ag-column-drop", "ag-header", "ag-row", "ag-cell"]):
            return True
    
    return False


def is_filtered_url(url: str) -> bool:
    """Check if a URL should be filtered out."""
    if not url:
        return False
    
    url_lower = url.lower()
    
    try:
        parsed = urlparse(url)
        host = parsed.netloc.lower()
        
        # FIRST: Check if it's an allowed domain (never filter these)
        for allowed in ALLOWED_DOMAINS:
            if allowed in host:
                return False
        
        # Check domain matches for filtering
        for domain in FILTERED_DOMAINS:
            if domain in host:
                return True
    except Exception:
        pass
    
    # Check URL patterns
    for pattern in FILTERED_URL_PATTERNS:
        if re.search(pattern, url_lower):
            return True
    
    return False


def filter_events(events: List[Dict[str, Any]], aggressive: bool = False) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    """
    Filter events to remove third-party network requests.
    If aggressive=True, also removes event types not useful for locator generation.
    Returns filtered events and stats.
    """
    filtered = []
    stats = {
        "total_events": len(events),
        "kept_events": 0,
        "filtered_network_requests": 0,
        "filtered_lifecycle_events": 0,
        "filtered_by_domain": {},
    }
    
    for event in events:
        if not isinstance(event, dict):
            continue
        
        event_type = (event.get("type") or "").lower()
        
        # In aggressive mode, filter out events not useful for locators
        if aggressive:
            if event_type not in LOCATOR_USEFUL_EVENT_TYPES and event_type != "network_request":
                stats["filtered_lifecycle_events"] += 1
                continue
        
        # Filter network_request events
        if event_type == "network_request":
            request_url = event.get("requestUrl") or ""
            
            if is_filtered_url(request_url):
                stats["filtered_network_requests"] += 1
                
                # Track which domain was filtered
                try:
                    domain = urlparse(request_url).netloc
                    stats["filtered_by_domain"][domain] = stats["filtered_by_domain"].get(domain, 0) + 1
                except Exception:
                    pass
                
                continue  # Skip this event
            
            # In aggressive mode, filter ALL network requests 
            # (codegen_to_json.py ignores them anyway)
            if aggressive:
                stats["filtered_network_requests"] += 1
                continue
        
        filtered.append(event)
        stats["kept_events"] += 1
    
    return filtered, stats


def collapse_input_events(events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Collapse consecutive input events for the same field into a single event.
    
    The Playwright recorder fires an input event on every keystroke, so typing "test"
    creates 4 events with values "t", "te", "tes", "test". This function keeps only
    the final value for each field within a sequence.
    
    A sequence breaks when:
    - A different event type occurs (click, navigation, etc.)
    - A different fieldName is encountered
    - There's a gap of more than 5 seconds between inputs
    """
    if not events:
        return []
    
    result = []
    pending_input: Dict[str, Dict[str, Any]] = {}  # fieldName -> last input event
    last_input_time: Dict[str, float] = {}  # fieldName -> timestamp
    
    TIME_GAP_THRESHOLD = 5.0  # seconds
    
    def flush_pending():
        """Add all pending input events to result."""
        for field_name in list(pending_input.keys()):
            result.append(pending_input[field_name])
        pending_input.clear()
        last_input_time.clear()
    
    for event in events:
        if not isinstance(event, dict):
            continue
        
        event_type = (event.get("type") or "").lower()
        
        if event_type == "input":
            field_name = event.get("fieldName") or event.get("name") or ""
            timestamp_str = event.get("timestamp") or ""
            
            # Parse timestamp
            current_time = 0.0
            try:
                from datetime import datetime
                if timestamp_str:
                    dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                    current_time = dt.timestamp()
            except Exception:
                pass
            
            # Check if this is a continuation of the same field input
            if field_name in pending_input:
                last_time = last_input_time.get(field_name, 0)
                time_gap = current_time - last_time if current_time and last_time else 0
                
                if time_gap <= TIME_GAP_THRESHOLD:
                    # Same field, within time window - replace with newer value
                    pending_input[field_name] = event
                    last_input_time[field_name] = current_time
                else:
                    # Time gap too large - flush old and start new
                    result.append(pending_input[field_name])
                    pending_input[field_name] = event
                    last_input_time[field_name] = current_time
            else:
                # New field
                pending_input[field_name] = event
                last_input_time[field_name] = current_time
        else:
            # Non-input event - flush all pending inputs first
            flush_pending()
            result.append(event)
    
    # Flush any remaining pending inputs
    flush_pending()
    
    return result


def get_meaningful_steps(events: List[Dict[str, Any]]) -> Set[int]:
    """Get step numbers for events that should keep their DOM snapshots."""
    meaningful_steps = set()
    
    for event in events:
        if not isinstance(event, dict):
            continue
        
        event_type = (event.get("type") or "").lower()
        step = event.get("step")
        
        if event_type in MEANINGFUL_EVENT_TYPES and step is not None:
            meaningful_steps.add(step)
    
    return meaningful_steps


def filter_dom_snapshots(
    dom_metadata: List[Dict[str, Any]], 
    meaningful_steps: Set[int],
    remove_empty: bool = True
) -> Tuple[List[Dict[str, Any]], int]:
    """
    Filter DOM snapshots to only keep those for meaningful events.
    If remove_empty=True (default), also removes empty {} entries.
    Returns filtered snapshots and count of removed.
    """
    if not dom_metadata:
        return [], 0
    
    filtered = []
    removed = 0
    
    for snapshot in dom_metadata:
        if not isinstance(snapshot, dict):
            continue
        
        # Remove empty entries (just {} with no useful data)
        if remove_empty and not snapshot:
            removed += 1
            continue
        
        step = snapshot.get("snapshotStep")
        
        # Keep if step is in meaningful steps, or if step is unknown (be conservative)
        if step is None or step in meaningful_steps:
            # If snapshot is a dict of field entries (not a simple snapshot object),
            # filter out AG Grid noise fields
            if "snapshotStep" not in snapshot:
                # This is a field registry dict - filter AG Grid noise
                cleaned_snapshot = {}
                for key, field_data in snapshot.items():
                    if isinstance(field_data, dict):
                        # Create a temp field dict to check
                        temp_field = {"key": key, **field_data}
                        if not is_ag_grid_noise(temp_field):
                            cleaned_snapshot[key] = field_data
                        else:
                            removed += 1
                    else:
                        cleaned_snapshot[key] = field_data
                if cleaned_snapshot:  # Only add if not empty after filtering
                    filtered.append(cleaned_snapshot)
            else:
                filtered.append(snapshot)
        else:
            removed += 1
    
    return filtered, removed


def deduplicate_display_fields(fields: List[Dict[str, Any]], aggressive: bool = False) -> Tuple[List[Dict[str, Any]], int, int, int]:
    """
    Deduplicate display_fields by key+selector combination.
    If aggressive=True, also removes recorder UI elements and container noise,
    and keeps only the most specific selector for each text.
    Returns (deduplicated list, duplicates removed, recorder UI removed, noise removed).
    """
    if not fields:
        return [], 0, 0, 0
    
    seen_key_selector: Set[str] = set()
    unique = []
    duplicates = 0
    recorder_ui_removed = 0
    noise_removed = 0
    
    # First pass: collect all fields, filtering out recorder UI and noise
    candidates = []
    for field in fields:
        if not isinstance(field, dict):
            continue
        
        # In aggressive mode, filter recorder UI elements
        if aggressive and is_recorder_ui_element(field):
            recorder_ui_removed += 1
            continue
        
        # In aggressive mode, filter container noise
        if aggressive and is_container_noise(field):
            noise_removed += 1
            continue
        
        # In aggressive mode, filter AG Grid internal elements
        if aggressive and is_ag_grid_noise(field):
            noise_removed += 1
            continue
        
        candidates.append(field)
    
    # In aggressive mode, for each normalized_text, keep only the most specific selector
    if aggressive:
        # Group by normalized_text
        text_to_fields: Dict[str, List[Dict[str, Any]]] = {}
        for field in candidates:
            norm_text = field.get("normalized_text") or field.get("text") or ""
            if norm_text:
                text_to_fields.setdefault(norm_text, []).append(field)
        
        # For each group, pick the one with the longest (most specific) selector
        best_fields = []
        for norm_text, field_list in text_to_fields.items():
            if len(field_list) == 1:
                best_fields.append(field_list[0])
            else:
                # Pick the one with longest selector (most specific/deepest)
                best = max(field_list, key=lambda f: len(f.get("selector") or ""))
                best_fields.append(best)
                duplicates += len(field_list) - 1
        
        candidates = best_fields
    
    # Final deduplication by key+selector
    for field in candidates:
        key = field.get("key") or ""
        selector = field.get("selector") or ""
        unique_id = f"{key}|{selector}"
        
        if unique_id in seen_key_selector:
            duplicates += 1
            continue
        
        seen_key_selector.add(unique_id)
        unique.append(field)
    
    return unique, duplicates, recorder_ui_removed, noise_removed


def deduplicate_list_by_keys(
    items: List[Dict[str, Any]], 
    key_fields: List[str]
) -> Tuple[List[Dict[str, Any]], int]:
    """Generic deduplication for lists of dicts by specified key fields."""
    if not items:
        return [], 0
    
    seen: Set[str] = set()
    unique = []
    duplicates = 0
    
    for item in items:
        if not isinstance(item, dict):
            continue
        
        # Build unique ID from key fields
        parts = [str(item.get(k) or "") for k in key_fields]
        unique_id = "|".join(parts)
        
        if unique_id in seen:
            duplicates += 1
            continue
        
        seen.add(unique_id)
        unique.append(item)
    
    return unique, duplicates


# =============================================================================
# MAIN PROCESSING
# =============================================================================

def process_raw_log(data: Dict[str, Any], aggressive: bool = False) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Process a raw log JSON and return cleaned version with stats.
    
    If aggressive=True:
    - Removes ALL network_request events (not used for locator generation)
    - Removes dom_loaded, load, and other lifecycle events
    - Removes recorder UI elements from display_fields
    - Removes container noise (concatenated text patterns)
    """
    stats = {
        "original_size_estimate": 0,
        "cleaned_size_estimate": 0,
        "events": {},
        "dom_snapshots_removed": 0,
        "display_fields_deduped": 0,
        "display_fields_recorder_ui": 0,
        "display_fields_noise": 0,
        "mandatory_fields_deduped": 0,
        "readonly_fields_deduped": 0,
        "messages_deduped": 0,
        "popups_deduped": 0,
    }
    
    result = {}
    
    # 1. Filter events
    events = data.get("events") or []
    filtered_events, event_stats = filter_events(events, aggressive=aggressive)
    
    # 1b. Collapse consecutive input events (keep only final value per field)
    original_count = len(filtered_events)
    filtered_events = collapse_input_events(filtered_events)
    collapsed_count = original_count - len(filtered_events)
    event_stats["input_events_collapsed"] = collapsed_count
    
    result["events"] = filtered_events
    stats["events"] = event_stats
    
    # Get meaningful steps for DOM snapshot filtering
    meaningful_steps = get_meaningful_steps(filtered_events)
    
    # 2. Filter/deduplicate top-level Learn fields
    
    # display_fields
    display_fields = data.get("display_fields") or []
    display_deduped, display_dupes, recorder_ui, noise = deduplicate_display_fields(display_fields, aggressive=aggressive)
    result["display_fields"] = display_deduped
    stats["display_fields_deduped"] = display_dupes
    stats["display_fields_recorder_ui"] = recorder_ui
    stats["display_fields_noise"] = noise
    
    # mandatory_fields
    mandatory = data.get("mandatory_fields") or []
    mandatory_deduped, mandatory_dupes = deduplicate_list_by_keys(mandatory, ["key", "selector"])
    result["mandatory_fields"] = mandatory_deduped
    stats["mandatory_fields_deduped"] = mandatory_dupes
    
    # readonly_fields
    readonly = data.get("readonly_fields") or []
    readonly_deduped, readonly_dupes = deduplicate_list_by_keys(readonly, ["key", "selector"])
    result["readonly_fields"] = readonly_deduped
    stats["readonly_fields_deduped"] = readonly_dupes
    
    # messages
    messages = data.get("messages") or []
    messages_deduped, messages_dupes = deduplicate_list_by_keys(messages, ["selector", "messageText"])
    result["messages"] = messages_deduped
    stats["messages_deduped"] = messages_dupes
    
    # popups
    popups = data.get("popups") or []
    popups_deduped, popups_dupes = deduplicate_list_by_keys(popups, ["selector", "messageText"])
    result["popups"] = popups_deduped
    stats["popups_deduped"] = popups_dupes
    
    # inline_errors
    inline_errors = data.get("inline_errors") or []
    inline_deduped, _ = deduplicate_list_by_keys(inline_errors, ["selector", "messageText"])
    result["inline_errors"] = inline_deduped
    
    # dom_metadata (top-level flattened version)
    dom_metadata_top = data.get("dom_metadata") or []
    if isinstance(dom_metadata_top, list):
        dom_filtered, dom_removed = filter_dom_snapshots(dom_metadata_top, meaningful_steps)
        result["dom_metadata"] = dom_filtered
        stats["dom_snapshots_removed"] += dom_removed
    else:
        result["dom_metadata"] = dom_metadata_top
    
    # Copy other fields, filtering actions array
    for key in ["human_marked_verifications", "navigation_events"]:
        if key in data:
            result[key] = data[key]
    
    # Filter actions array (same as events - contains network_request entries)
    if "actions" in data:
        actions = data["actions"] or []
        if isinstance(actions, list):
            filtered_actions, _ = filter_events(actions, aggressive=aggressive)
            # Also collapse input events in actions (always, not just in aggressive mode)
            filtered_actions = collapse_input_events(filtered_actions)
            result["actions"] = filtered_actions
        else:
            result["actions"] = actions
    
    # 3. Process learn_enriched block
    if "learn_enriched" in data:
        learn_enriched = data["learn_enriched"]
        result["learn_enriched"] = {}
        
        # dom_metadata inside learn_enriched
        if "dom_metadata" in learn_enriched:
            dom_meta = learn_enriched["dom_metadata"]
            if isinstance(dom_meta, list):
                dom_filtered, dom_removed = filter_dom_snapshots(dom_meta, meaningful_steps)
                result["learn_enriched"]["dom_metadata"] = dom_filtered
                stats["dom_snapshots_removed"] += dom_removed
            else:
                result["learn_enriched"]["dom_metadata"] = dom_meta
        
        # human_marks - copy as-is
        if "human_marks" in learn_enriched:
            result["learn_enriched"]["human_marks"] = learn_enriched["human_marks"]
        
        # human_marked_verifications - copy as-is
        if "human_marked_verifications" in learn_enriched:
            result["learn_enriched"]["human_marked_verifications"] = learn_enriched["human_marked_verifications"]
        
        # navigation_events - copy as-is (these are clean navigation events)
        if "navigation_events" in learn_enriched:
            result["learn_enriched"]["navigation_events"] = learn_enriched["navigation_events"]
        
        # actions inside learn_enriched - filter network requests
        if "actions" in learn_enriched:
            le_actions = learn_enriched["actions"] or []
            if isinstance(le_actions, list):
                filtered_le_actions, _ = filter_events(le_actions, aggressive=aggressive)
                filtered_le_actions = collapse_input_events(filtered_le_actions)
                result["learn_enriched"]["actions"] = filtered_le_actions
            else:
                result["learn_enriched"]["actions"] = le_actions
        
        # flattened block
        if "flattened" in learn_enriched:
            flattened = learn_enriched["flattened"]
            result["learn_enriched"]["flattened"] = {}
            
            for key in flattened:
                val = flattened[key]
                if key == "display_fields" and isinstance(val, list):
                    deduped, _, _, _ = deduplicate_display_fields(val, aggressive=aggressive)
                    result["learn_enriched"]["flattened"][key] = deduped
                elif key in ["mandatory_fields", "readonly_fields"] and isinstance(val, list):
                    deduped, _ = deduplicate_list_by_keys(val, ["key", "selector"])
                    result["learn_enriched"]["flattened"][key] = deduped
                elif key == "dom_metadata" and isinstance(val, list):
                    filtered_dm, _ = filter_dom_snapshots(val, meaningful_steps)
                    result["learn_enriched"]["flattened"][key] = filtered_dm
                elif key == "actions" and isinstance(val, list):
                    # Filter network requests from flattened.actions
                    filtered_flat_actions, _ = filter_events(val, aggressive=aggressive)
                    filtered_flat_actions = collapse_input_events(filtered_flat_actions)
                    result["learn_enriched"]["flattened"][key] = filtered_flat_actions
                else:
                    result["learn_enriched"]["flattened"][key] = val
    
    return result, stats


def format_size(size_bytes: int) -> str:
    """Format bytes as human-readable size."""
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} TB"


def main():
    parser = argparse.ArgumentParser(
        description="Clean up raw_logs JSON files by filtering and deduplicating"
    )
    parser.add_argument("input_file", help="Path to the raw log JSON file")
    parser.add_argument(
        "--output", "-o",
        help="Output file path (default: overwrite input file)"
    )
    parser.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Show stats without writing output"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed filtering stats"
    )
    parser.add_argument(
        "--aggressive", "-a",
        action="store_true",
        help="Aggressive mode: remove ALL network requests, lifecycle events, recorder UI, and noise patterns. Best for locator generation."
    )
    
    args = parser.parse_args()
    
    input_path = Path(args.input_file)
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        sys.exit(1)
    
    output_path = Path(args.output) if args.output else input_path
    
    print(f"Loading: {input_path}")
    original_size = input_path.stat().st_size
    print(f"Original size: {format_size(original_size)}")
    
    # Load JSON
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Warning: Invalid JSON (possibly truncated): {e}")
        print("Attempting to repair truncated JSON...")
        
        # Try to repair truncated JSON by finding last complete structure
        try:
            with open(input_path, "r", encoding="utf-8") as f:
                raw_content = f.read()
            
            # Find the last complete object by looking for "}," or "}" patterns
            # and closing all open brackets/braces
            
            # Strategy: find last valid closing brace and trim there
            last_valid_pos = len(raw_content)
            
            # Look for last complete object (ends with },)
            last_obj_end = raw_content.rfind('},')
            if last_obj_end > 0:
                last_valid_pos = last_obj_end + 1  # Include the }
            
            trimmed = raw_content[:last_valid_pos].rstrip()
            
            # Remove trailing comma if present
            if trimmed.endswith(','):
                trimmed = trimmed[:-1]
            
            # Count unclosed brackets and braces
            open_braces = trimmed.count('{') - trimmed.count('}')
            open_brackets = trimmed.count('[') - trimmed.count(']')
            
            # Close them in reverse order (brackets first, then braces typically)
            trimmed += ']' * open_brackets + '}' * open_braces
            
            try:
                data = json.loads(trimmed)
                chars_removed = len(raw_content) - last_valid_pos
                print(f"✅ Successfully repaired by trimming {chars_removed:,} chars and closing {open_brackets} brackets, {open_braces} braces")
            except json.JSONDecodeError as inner_e:
                print(f"First repair attempt failed: {inner_e}")
                
                # More aggressive repair: find last "events" array and close it
                events_end = raw_content.rfind('"events"')
                if events_end > 0:
                    # Find the opening bracket of events array
                    bracket_start = raw_content.find('[', events_end)
                    if bracket_start > 0:
                        # Find last complete event object
                        search_area = raw_content[bracket_start:]
                        last_event = search_area.rfind('},')
                        if last_event > 0:
                            trimmed = raw_content[:bracket_start + last_event + 1]
                            open_braces = trimmed.count('{') - trimmed.count('}')
                            open_brackets = trimmed.count('[') - trimmed.count(']')
                            trimmed += ']' * open_brackets + '}' * open_braces
                            data = json.loads(trimmed)
                            print(f"✅ Repaired with aggressive trim")
                
        except Exception as repair_error:
            print(f"Error: Could not repair JSON: {repair_error}")
            sys.exit(1)
    
    # Process
    print("\nProcessing...")
    if args.aggressive:
        print("🔥 AGGRESSIVE MODE: Optimizing for locator generation")
    cleaned, stats = process_raw_log(data, aggressive=args.aggressive)
    
    # Calculate new size
    cleaned_json = json.dumps(cleaned, indent=2)
    new_size = len(cleaned_json.encode("utf-8"))
    
    # Print stats
    print("\n" + "=" * 60)
    print("CLEANUP STATISTICS")
    if args.aggressive:
        print("(Aggressive Mode)")
    print("=" * 60)
    
    event_stats = stats.get("events", {})
    print(f"\n📊 Events:")
    print(f"   Total events:              {event_stats.get('total_events', 0):,}")
    print(f"   Kept events:               {event_stats.get('kept_events', 0):,}")
    print(f"   Filtered network requests: {event_stats.get('filtered_network_requests', 0):,}")
    print(f"   Input events collapsed:    {event_stats.get('input_events_collapsed', 0):,}")
    if args.aggressive:
        print(f"   Filtered lifecycle events: {event_stats.get('filtered_lifecycle_events', 0):,}")
    
    if args.verbose and event_stats.get("filtered_by_domain"):
        print(f"\n   Filtered by domain:")
        for domain, count in sorted(
            event_stats["filtered_by_domain"].items(),
            key=lambda x: -x[1]
        )[:15]:
            print(f"      {domain}: {count:,}")
    
    print(f"\n🗂️  DOM & Fields:")
    print(f"   DOM snapshots removed:     {stats.get('dom_snapshots_removed', 0):,}")
    print(f"   display_fields deduped:    {stats.get('display_fields_deduped', 0):,}")
    if args.aggressive:
        print(f"   display_fields recorder UI:{stats.get('display_fields_recorder_ui', 0):,}")
        print(f"   display_fields noise:      {stats.get('display_fields_noise', 0):,}")
    print(f"   mandatory_fields deduped:  {stats.get('mandatory_fields_deduped', 0):,}")
    print(f"   readonly_fields deduped:   {stats.get('readonly_fields_deduped', 0):,}")
    print(f"   messages deduped:          {stats.get('messages_deduped', 0):,}")
    print(f"   popups deduped:            {stats.get('popups_deduped', 0):,}")
    
    print(f"\n💾 File Size:")
    print(f"   Original:  {format_size(original_size)}")
    print(f"   Cleaned:   {format_size(new_size)}")
    reduction = ((original_size - new_size) / original_size) * 100 if original_size > 0 else 0
    print(f"   Reduction: {reduction:.1f}%")
    
    print("=" * 60)
    
    # Write output
    if args.dry_run:
        print("\n[DRY RUN] No files modified.")
    else:
        print(f"\nWriting: {output_path}")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned_json)
        print("✅ Done!")


if __name__ == "__main__":
    main()
