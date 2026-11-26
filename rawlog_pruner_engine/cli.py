"""
CLI Interface for Raw Log Pruner Engine
=======================================
Command-line driver for running single-file or batch pruning across raw logs.
"""

import sys
import argparse
from pathlib import Path
from typing import List

from .pruner import RawLogPruner

def print_banner():
    print("""
========================================================================
           RAW LOG PRUNER & MAXIMUM COMPRESSION ENGINE                 
      The 5-Pillar Post-Processing Telemetry Optimization System       
========================================================================
""")

def print_metrics(m: dict):
    print("------------------------------------------------------------------------")
    print(f"File Processed : {m['input_file']}")
    print(f"Output File    : {m['output_file']}")
    print(f"Schema Type    : {m['schema_detected']}")
    print(f"Original Size  : {m['initial_bytes']:,} Bytes ({m['initial_bytes'] / 1024 / 1024:.2f} MB)")
    print(f"Pruned Size    : {m['final_bytes']:,} Bytes ({m['final_bytes'] / 1024 / 1024:.2f} MB)")
    print(f"Net Savings    : {m['savings_bytes']:,} Bytes ({m['savings_bytes'] / 1024 / 1024:.2f} MB)")
    print(f"Reduction Rate : [{m['savings_pct']:.2f}% REDUCTION]")
    print(f"Event Timeline : {m['initial_events']} events -> {m['final_events']} events")
    print(f"Keyframe Count : {m['keyframes_count']} pages mapped")
    print(f"Unique Controls: {m['unique_controls']:,} interactive locators preserved")
    if m.get('cleaned_images_count', 0) > 0:
        print(f"Images Cleaned : [CLEANED] {m['cleaned_images_count']} orphaned PNGs ({m['cleaned_image_bytes'] / 1024 / 1024:.2f} MB freed)")
    print(f"Execution Time : {m['duration_seconds']:.2f} seconds")
    print("------------------------------------------------------------------------\n")

def main():
    parser = argparse.ArgumentParser(
        description="Raw Log Pruner Engine: Post-process and compress bloated raw logs using the 5 Pillars."
    )
    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Path to a single raw log JSON file or a directory containing raw logs."
    )
    parser.add_argument(
        "--output", "-o",
        help="Optional custom output path for single-file mode."
    )
    parser.add_argument(
        "--suffix", "-s",
        default="_pruned_version",
        help="Suffix to append to output file name (default: '_pruned_version')."
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="Overwrite original file (a .bak backup will be created automatically)."
    )
    parser.add_argument(
        "--clean-screenshots",
        action="store_true",
        help="Delete orphaned intermediate keystroke screenshots to save visual disk space."
    )
    parser.add_argument(
        "--format", "-f",
        choices=["original", "hybrid", "v2"],
        default="original",
        help="Output schema format: 'original' preserves exact original top-level keys & control attributes; 'hybrid' includes both original keys and v2 keyframes; 'v2' emits pure v2 delta schema (default: 'original')."
    )

    args = parser.parse_args()
    print_banner()

    target_path = Path(args.input).resolve()
    if not target_path.exists():
        print(f"[Error] Target path does not exist: {target_path}")
        sys.exit(1)

    files_to_process: List[Path] = []
    if target_path.is_file():
        files_to_process.append(target_path)
    else:
        # Directory mode: search for app_json_*.json
        files_to_process = sorted([
            p for p in target_path.glob("app_json_*.json")
            if not p.name.endswith(f"{args.suffix}.json") and not p.name.endswith("_pruned.json") and not p.name.endswith(".bak")
        ])

    if not files_to_process:
        print(f"[Warn] No candidate raw log files found in: {target_path}")
        sys.exit(0)

    print(f"[Info] Found {len(files_to_process)} file(s) to process.\n")

    total_saved_bytes = 0
    total_orig_bytes = 0

    for file_path in files_to_process:
        if args.in_place:
            # Create backup first
            backup_path = file_path.with_suffix(".json.bak")
            import shutil
            shutil.copy2(file_path, backup_path)
            out_file = file_path
        elif args.output:
            out_target = Path(args.output).resolve()
            if out_target.suffix != ".json" or len(files_to_process) > 1:
                out_target.mkdir(parents=True, exist_ok=True)
                stem = file_path.stem
                out_file = out_target / f"{stem}{args.suffix}.json"
            else:
                out_target.parent.mkdir(parents=True, exist_ok=True)
                out_file = out_target
        else:
            stem = file_path.stem
            out_file = file_path.parent / f"{stem}{args.suffix}.json"

        try:
            pruner = RawLogPruner(
                input_path=file_path,
                output_path=out_file,
                clean_screenshots=args.clean_screenshots,
                output_format=args.format
            )
            metrics = pruner.prune()
            print_metrics(metrics)
            total_orig_bytes += metrics['initial_bytes']
            total_saved_bytes += metrics['savings_bytes']
        except Exception as e:
            print(f"[Error] Failed to process {file_path.name}: {e}\n")

    if len(files_to_process) > 1:
        total_pct = (total_saved_bytes / total_orig_bytes * 100) if total_orig_bytes else 0
        print("========================================================================")
        print(f"BATCH SUMMARY: Processed {len(files_to_process)} files")
        print(f"Total Original Footprint: {total_orig_bytes / 1024 / 1024:.2f} MB")
        print(f"Total Bytes Saved       : {total_saved_bytes / 1024 / 1024:.2f} MB")
        print(f"Overall Reduction Rate  : [{total_pct:.2f}%]")
        print("========================================================================")

if __name__ == "__main__":
    main()
