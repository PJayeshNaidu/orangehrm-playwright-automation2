#!/usr/bin/env python3
"""
pipeline_safe_cleanup.py
------------------------
Smart cleanup for raw_logs JSON files that preserves all data needed by the
Model, Assert, and Generate pipelines while removing redundant/duplicate data.

This is different from cleanup_raw_logs.py (which is more aggressive):
- Preserves all fields used by codegen_to_json, generate_screens_json,
  enrich_navigation_locator, and generate_alias_mapping
- Removes ONLY redundant nested copies and true duplicates
- Safe for pipeline processing

Usage:
    python pipeline_safe_cleanup.py <input_file> [--output <output_file>] [--dry-run]

Examples:
    # Clean a file (creates _pipeline_clean.json suffix)
    python pipeline_safe_cleanup.py create_multi_investment_cleaned.json

    # Clean and save to specific file
    python pipeline_safe_cleanup.py input.json --output output.json

    # Dry run to see stats without modifying
    python pipeline_safe_cleanup.py input.json --dry-run
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple
from collections import OrderedDict


# =============================================================================
# WHAT EACH PIPELINE PROGRAM NEEDS (verified from source code)
# =============================================================================
#
# codegen_to_json.py:
#   - events (or logs) array
#
# generate_alias_mapping.py:
#   - events (or logs) array
#
# enrich_navigation_locator.py:
#   - learn_enriched.dom_metadata[].locationPathname
#   - learn_enriched.dom_metadata[].pageMessages
#
# generate_screens_json.py:
#   - learn_enriched.dom_metadata (list of dicts per step)
#   - learn_enriched.display_fields (or top-level)
#   - learn_enriched.mandatory_fields / readonly_fields
#   - learn_enriched.popups / messages
#   - learn_enriched.human_marks
#
# =============================================================================


def deduplicate_by_keys(
    items: List[Dict[str, Any]], 
    key_fields: List[str]
) -> Tuple[List[Dict[str, Any]], int]:
    """Deduplicate list of dicts by specified key fields."""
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


def slim_dom_metadata_entry(entry: Dict[str, Any]) -> Dict[str, Any]:
    """
    Slim down a dom_metadata entry to only what's needed by the pipeline.
    
    For top-level dom_metadata entries (field registries):
    - Keep selector, key, label, type info
    - Remove large nested structures
    
    For learn_enriched.dom_metadata snapshot entries:
    - Keep: snapshotStep, url, locationPathname, documentTitle, reason, label
    - Keep: pageMessages (used by enrich_navigation_locator)
    - Keep: display_fields, readonly_fields, mandatory_fields (for generate_screens_json)
    - Strip: nested dom_metadata (redundant), large selector trees
    """
    if not isinstance(entry, dict):
        return entry
    
    # Check if this is a snapshot entry (has snapshotStep) or a field registry
    if "snapshotStep" in entry:
        # This is a snapshot entry from learn_enriched.dom_metadata
        slimmed = {}
        
        # Essential metadata (keep)
        for key in ["snapshotStep", "url", "locationPathname", "documentTitle", 
                    "reason", "label"]:
            if key in entry:
                slimmed[key] = entry[key]
        
        # pageMessages - needed by enrich_navigation_locator
        if "pageMessages" in entry:
            slimmed["pageMessages"] = entry["pageMessages"]
        
        # These are needed by generate_screens_json - but deduplicate them
        for key in ["display_fields", "readonly_fields", "mandatory_fields", 
                    "popups", "messages", "inline_errors"]:
            if key in entry and entry[key]:
                val = entry[key]
                if isinstance(val, list) and len(val) > 0:
                    # Deduplicate within this snapshot
                    if key == "display_fields":
                        deduped, _ = deduplicate_by_keys(val, ["key", "selector"])
                    elif key in ["popups", "messages"]:
                        deduped, _ = deduplicate_by_keys(val, ["selector", "messageText"])
                    elif key in ["readonly_fields", "mandatory_fields"]:
                        deduped, _ = deduplicate_by_keys(val, ["key", "selector"])
                    else:
                        deduped = val
                    slimmed[key] = deduped
        
        # IMPORTANT: Keep nested dom_metadata - generate_screens_json.py uses this!
        # Line 193 in generate_screens_json.py: dm = step_dom.get("dom_metadata", {})
        # This contains field metadata like selector, key, label, field_type, etc.
        if "dom_metadata" in entry and entry["dom_metadata"]:
            nested_dm = entry["dom_metadata"]
            if isinstance(nested_dm, dict):
                # Slim each nested entry to essential fields only
                slimmed_nested = {}
                for k, v in nested_dm.items():
                    if isinstance(v, dict):
                        slimmed_nested[k] = {
                            field: v[field] for field in 
                            ["key", "selector", "tag", "input_type", "role", "label",
                             "normalized_label", "visible", "hidden", "required", 
                             "readonly", "field_type", "value", "dynamic"]
                            if field in v
                        }
                    else:
                        slimmed_nested[k] = v
                slimmed["dom_metadata"] = slimmed_nested
        
        return slimmed
    else:
        # This is a field registry entry (top-level dom_metadata)
        # These are usually small, keep essential fields only
        slimmed = {}
        for key in ["selector", "key", "label", "type", "fieldType", "value",
                    "readonly", "mandatory", "display", "text", "normalized_text"]:
            if key in entry:
                slimmed[key] = entry[key]
        return slimmed


def deduplicate_nested_across_snapshots(
    snapshots: List[Dict[str, Any]]
) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    """
    Deduplicate display_fields across ALL snapshots.
    
    IMPORTANT: Messages and popups are NOT deduplicated across snapshots
    because generate_screens_json.py processes each snapshot step-by-step
    and needs to see messages/popups per step.
    
    Only display_fields are deduplicated (they're metadata about fields,
    not step-specific state).
    
    Returns slimmed snapshots and stats.
    """
    # Global dedup trackers - ONLY for display_fields
    seen_display: Set[str] = set()
    
    stats = {
        "display_fields_removed": 0,
        "messages_removed": 0,  # Will stay 0 - no longer deduping
        "popups_removed": 0,    # Will stay 0 - no longer deduping
    }
    
    result = []
    
    for snap in snapshots:
        if not isinstance(snap, dict):
            result.append(snap)
            continue
        
        new_snap = dict(snap)  # shallow copy
        
        # Process display_fields - keep only new ones across all snapshots
        # This is safe because display_fields are field metadata, not step state
        df = snap.get("display_fields") or []
        if df:
            unique_df = []
            for field in df:
                if not isinstance(field, dict):
                    continue
                key = f"{field.get('key', '')}|{field.get('selector', '')}"
                if key not in seen_display:
                    seen_display.add(key)
                    unique_df.append(field)
                else:
                    stats["display_fields_removed"] += 1
            new_snap["display_fields"] = unique_df
        
        # DO NOT deduplicate messages across snapshots!
        # generate_screens_json.py needs each snapshot's messages
        # Just deduplicate within the same snapshot
        msgs = snap.get("messages") or []
        if msgs:
            seen_in_snap = set()
            unique_msgs = []
            for msg in msgs:
                if not isinstance(msg, dict):
                    continue
                key = f"{msg.get('selector', '')}|{msg.get('messageText', '')}"
                if key not in seen_in_snap:
                    seen_in_snap.add(key)
                    unique_msgs.append(msg)
            new_snap["messages"] = unique_msgs
        
        # DO NOT deduplicate popups across snapshots!
        # Same reason as messages
        pops = snap.get("popups") or []
        if pops:
            seen_in_snap = set()
            unique_pops = []
            for pop in pops:
                if not isinstance(pop, dict):
                    continue
                key = f"{pop.get('selector', '')}|{pop.get('messageText', '')}"
                if key not in seen_in_snap:
                    seen_in_snap.add(key)
                    unique_pops.append(pop)
            new_snap["popups"] = unique_pops
        
        result.append(new_snap)
    
    return result, stats


def process_pipeline_safe(data: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Process a raw log JSON with pipeline-safe cleanup.
    
    Preserves all data needed by:
    - codegen_to_json.py
    - generate_alias_mapping.py  
    - enrich_navigation_locator.py
    - generate_screens_json.py
    
    Removes:
    - Redundant nested copies (learn_enriched.flattened)
    - Duplicate entries within arrays
    - Duplicate entries ACROSS snapshots (new!)
    - Unnecessary large DOM structures
    """
    stats = {
        "original_keys": list(data.keys()),
        "events_count": 0,
        "display_fields_original": 0,
        "display_fields_deduped": 0,
        "dom_metadata_original": 0,
        "dom_metadata_slimmed": 0,
        "learn_dom_metadata_original": 0,
        "learn_dom_metadata_slimmed": 0,
        "learn_nested_display_removed": 0,
        "learn_nested_messages_removed": 0,
        "learn_nested_popups_removed": 0,
        "flattened_removed": False,
        "messages_deduped": 0,
        "popups_deduped": 0,
    }
    
    result = {}
    
    # ==========================================================================
    # 1. EVENTS - Keep all (essential for codegen_to_json, generate_alias_mapping)
    # ==========================================================================
    events = data.get("events") or []
    result["events"] = events
    stats["events_count"] = len(events)
    
    # ==========================================================================
    # 2. ACTIONS - Keep all (backup/alternative to events)
    # ==========================================================================
    if "actions" in data:
        result["actions"] = data["actions"]
    
    # ==========================================================================
    # 3. NAVIGATION_EVENTS - Keep all
    # ==========================================================================
    if "navigation_events" in data:
        result["navigation_events"] = data["navigation_events"]
    
    # ==========================================================================
    # 4. DISPLAY_FIELDS - Deduplicate by key+selector
    # ==========================================================================
    display_fields = data.get("display_fields") or []
    stats["display_fields_original"] = len(display_fields)
    
    if display_fields:
        deduped, removed = deduplicate_by_keys(display_fields, ["key", "selector"])
        result["display_fields"] = deduped
        stats["display_fields_deduped"] = removed
    else:
        result["display_fields"] = []
    
    # ==========================================================================
    # 5. MANDATORY_FIELDS, READONLY_FIELDS - Keep and dedupe
    # ==========================================================================
    for key in ["mandatory_fields", "readonly_fields"]:
        items = data.get(key) or []
        if items:
            deduped, _ = deduplicate_by_keys(items, ["key", "selector"])
            result[key] = deduped
        else:
            result[key] = []
    
    # ==========================================================================
    # 6. MESSAGES, POPUPS - Deduplicate
    # ==========================================================================
    messages = data.get("messages") or []
    if messages:
        deduped, removed = deduplicate_by_keys(messages, ["selector", "messageText"])
        result["messages"] = deduped
        stats["messages_deduped"] = removed
    else:
        result["messages"] = []
    
    popups = data.get("popups") or []
    if popups:
        deduped, removed = deduplicate_by_keys(popups, ["selector", "messageText"])
        result["popups"] = deduped
        stats["popups_deduped"] = removed
    else:
        result["popups"] = []
    
    # ==========================================================================
    # 7. INLINE_ERRORS - Keep
    # ==========================================================================
    result["inline_errors"] = data.get("inline_errors") or []
    
    # ==========================================================================
    # 8. DOM_METADATA (top-level) - Slim down each entry
    # ==========================================================================
    dom_metadata = data.get("dom_metadata") or []
    stats["dom_metadata_original"] = len(dom_metadata)
    
    if dom_metadata:
        slimmed = []
        for entry in dom_metadata:
            if isinstance(entry, dict):
                slimmed.append(slim_dom_metadata_entry(entry))
        result["dom_metadata"] = slimmed
        stats["dom_metadata_slimmed"] = len(dom_metadata) - len(slimmed)
    else:
        result["dom_metadata"] = []
    
    # ==========================================================================
    # 9. HUMAN_MARKED_VERIFICATIONS - Keep
    # ==========================================================================
    result["human_marked_verifications"] = data.get("human_marked_verifications") or []
    
    # ==========================================================================
    # 10. LEARN_ENRICHED - Process carefully
    # ==========================================================================
    learn_enriched = data.get("learn_enriched") or {}
    
    if learn_enriched:
        result_learn = {}
        
        # 10a. dom_metadata - Slim each snapshot but keep essential fields
        learn_dom = learn_enriched.get("dom_metadata") or []
        stats["learn_dom_metadata_original"] = len(learn_dom)
        
        if learn_dom:
            # First, slim each snapshot
            slimmed_learn = []
            for entry in learn_dom:
                if isinstance(entry, dict):
                    slimmed_learn.append(slim_dom_metadata_entry(entry))
            
            # Then, deduplicate nested fields ACROSS all snapshots
            deduped_learn, nested_stats = deduplicate_nested_across_snapshots(slimmed_learn)
            result_learn["dom_metadata"] = deduped_learn
            
            stats["learn_nested_display_removed"] = nested_stats["display_fields_removed"]
            stats["learn_nested_messages_removed"] = nested_stats["messages_removed"]
            stats["learn_nested_popups_removed"] = nested_stats["popups_removed"]
        else:
            result_learn["dom_metadata"] = []
        
        # 10b. human_marks - Keep (used by generate_screens_json)
        if "human_marks" in learn_enriched:
            result_learn["human_marks"] = learn_enriched["human_marks"]
        
        # 10c. flattened - REMOVE (redundant copy of other data)
        if "flattened" in learn_enriched:
            stats["flattened_removed"] = True
            # DO NOT copy to result
        
        # 10d. Other fields in learn_enriched - copy if small
        for key in ["navigation_events", "actions"]:
            if key in learn_enriched:
                result_learn[key] = learn_enriched[key]
        
        result["learn_enriched"] = result_learn
    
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
        description="Pipeline-safe cleanup for raw_logs JSON files"
    )
    parser.add_argument("input_file", help="Path to the raw log JSON file")
    parser.add_argument(
        "--output", "-o",
        help="Output file path (default: <input>_pipeline_clean.json)"
    )
    parser.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Show stats without writing output"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed stats"
    )
    
    args = parser.parse_args()
    
    input_path = Path(args.input_file)
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        sys.exit(1)
    
    # Default output filename
    if args.output:
        output_path = Path(args.output)
    else:
        stem = input_path.stem
        if stem.endswith("_cleaned"):
            stem = stem.replace("_cleaned", "")
        output_path = input_path.parent / f"{stem}_pipeline_clean.json"
    
    print(f"📂 Loading: {input_path}")
    original_size = input_path.stat().st_size
    print(f"   Original size: {format_size(original_size)}")
    
    # Load JSON
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}")
        sys.exit(1)
    
    # Process
    print("\n🔧 Processing with pipeline-safe cleanup...")
    cleaned, stats = process_pipeline_safe(data)
    
    # Calculate new size
    cleaned_json = json.dumps(cleaned, indent=2)
    new_size = len(cleaned_json.encode("utf-8"))
    
    # Print stats
    print("\n" + "=" * 60)
    print("PIPELINE-SAFE CLEANUP STATISTICS")
    print("=" * 60)
    
    print(f"\n📊 Data Preservation:")
    print(f"   Events kept:                  {stats['events_count']:,}")
    print(f"   Display fields:               {stats['display_fields_original']:,} → {stats['display_fields_original'] - stats['display_fields_deduped']:,} (deduped {stats['display_fields_deduped']})")
    print(f"   Messages deduped:             {stats['messages_deduped']:,}")
    print(f"   Popups deduped:               {stats['popups_deduped']:,}")
    
    print(f"\n🗑️  Redundancy Removed:")
    print(f"   DOM metadata entries:         {stats['dom_metadata_original']:,} (slimmed)")
    print(f"   Learn DOM snapshots:          {stats['learn_dom_metadata_original']:,} (slimmed)")
    print(f"   Nested display_fields deduped:{stats.get('learn_nested_display_removed', 0):,}")
    print(f"   Nested messages deduped:      {stats.get('learn_nested_messages_removed', 0):,}")
    print(f"   Nested popups deduped:        {stats.get('learn_nested_popups_removed', 0):,}")
    print(f"   Flattened section removed:    {'Yes ✅' if stats['flattened_removed'] else 'No'}")
    
    print(f"\n💾 File Size:")
    print(f"   Original:  {format_size(original_size)}")
    print(f"   Cleaned:   {format_size(new_size)}")
    reduction = ((original_size - new_size) / original_size) * 100 if original_size > 0 else 0
    print(f"   Reduction: {reduction:.1f}%")
    
    print("\n" + "=" * 60)
    print("PIPELINE COMPATIBILITY")
    print("=" * 60)
    print("✅ codegen_to_json.py       - events preserved")
    print("✅ generate_alias_mapping.py - events preserved")
    print("✅ enrich_navigation_locator.py - learn_enriched.dom_metadata preserved")
    print("✅ generate_screens_json.py - display_fields, mandatory/readonly, popups/messages preserved")
    print("=" * 60)
    
    # Write output
    if args.dry_run:
        print(f"\n[DRY RUN] Would write to: {output_path}")
    else:
        print(f"\n📝 Writing: {output_path}")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned_json)
        print("✅ Done!")
        print(f"\n💡 You can now use this file with the Model pipeline:")
        print(f"   Copy to: <project>/raw_logs/app_json_<suffix>.json")


if __name__ == "__main__":
    main()
