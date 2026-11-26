#!/usr/bin/env python3
"""
feature_examples_backfill.py
----------------------------

Re-populates the Examples table in a generated Gherkin .feature file
using the testdata JSON files produced by testdata_binder.py.

Pipeline order:
  5)   gherkin_from_tstc          → generates .feature (may have placeholder/fallback values)
  5.1) testdata_binder            → generates testdata/<Suffix>_ScenarioN.json (with real data)
  5.2) feature_examples_backfill  → patches the .feature Examples rows with testdata JSON values

Usage:
  python -m src.feature_examples_backfill \
      --feature <path/to/feature.feature> \
      --testdata-dir <path/to/testdata> \
      --scenario-suffix <Suffix>
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Optional


def load_testdata(testdata_dir: Path, scenario_suffix: str) -> Dict[int, Dict[str, str]]:
    """
    Load all testdata JSONs for a given scenario suffix.

    Returns:
        Dict mapping scenario_index (1-based) -> {key: value}
    """
    result: Dict[int, Dict[str, str]] = {}

    for path in sorted(testdata_dir.glob(f"{scenario_suffix}_Scenario*.json")):
        # Extract scenario number from filename: <Suffix>_Scenario<N>.json
        match = re.search(r'_Scenario(\d+)\.json$', path.name)
        if not match:
            continue
        idx = int(match.group(1))
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            # Flatten: only keep string values; stringify complex objects
            flat: Dict[str, str] = {}
            for k, v in data.items():
                if isinstance(v, str):
                    flat[k] = v
                elif isinstance(v, (int, float)):
                    flat[k] = str(v)
                elif isinstance(v, dict):
                    # For complex objects like targetRow, use the index if available
                    if "index" in v:
                        flat[k] = str(v["index"])
                    else:
                        flat[k] = json.dumps(v)
                else:
                    flat[k] = str(v)
            result[idx] = flat
        except Exception as e:
            print(f"⚠ Could not read {path}: {e}")

    return result


def backfill_feature(
    feature_path: Path,
    testdata_dir: Path,
    scenario_suffix: str,
    debug: bool = False,
) -> str:
    """
    Read a .feature file, replace Examples table data rows
    with values from testdata JSONs.

    Returns the updated feature text.
    """
    if not feature_path.exists():
        raise FileNotFoundError(f"Feature file not found: {feature_path}")

    lines = feature_path.read_text(encoding="utf-8").splitlines()
    testdata = load_testdata(testdata_dir, scenario_suffix)

    if debug:
        print(f"[DEBUG] Loaded testdata for {len(testdata)} scenario(s)")
        for idx, data in testdata.items():
            print(f"  Scenario{idx}: {data}")

    if not testdata:
        if debug:
            print("[DEBUG] No testdata JSONs found, returning feature unchanged")
        return "\n".join(lines) + "\n"

    # Parse the feature file line-by-line to find Examples tables
    # and replace data rows with testdata values
    out_lines: List[str] = []
    current_scenario_idx = 0
    in_examples = False
    headers: List[str] = []
    headers_line_seen = False
    data_rows_replaced = False

    for i, line in enumerate(lines):
        stripped = line.strip()

        # Detect scenario tags to track which scenario we're in
        # Pattern: @Suffix_ScenarioN
        tag_match = re.match(
            rf'^\s*@{re.escape(scenario_suffix)}_Scenario(\d+)\s*$',
            stripped,
        )
        if tag_match:
            current_scenario_idx = int(tag_match.group(1))
            in_examples = False
            headers = []
            headers_line_seen = False
            data_rows_replaced = False
            out_lines.append(line)
            continue

        # Detect "Examples:" marker
        if stripped.lower().startswith("examples:"):
            in_examples = True
            headers = []
            headers_line_seen = False
            data_rows_replaced = False
            out_lines.append(line)
            continue

        # Inside Examples block: first pipe-row is the header
        if in_examples and stripped.startswith("|"):
            if not headers_line_seen:
                # This is the header row — parse column names
                headers = [
                    h.strip() for h in stripped.split("|")
                    if h.strip()
                ]
                headers_line_seen = True
                out_lines.append(line)
                continue
            else:
                # This is a data row — replace it (or skip old ones)
                if not data_rows_replaced:
                    # Replace with testdata JSON values
                    scenario_data = testdata.get(current_scenario_idx, {})

                    if scenario_data and headers:
                        row_values = []
                        for h in headers:
                            val = scenario_data.get(h, "")
                            if not val:
                                # Keep original value if testdata doesn't have it
                                # Parse original row to get the old value
                                old_cells = [
                                    c.strip() for c in stripped.split("|")
                                    if c.strip()
                                ]
                                col_idx = headers.index(h)
                                if col_idx < len(old_cells):
                                    val = old_cells[col_idx]
                                else:
                                    val = h  # fallback to key name
                            row_values.append(val)

                        # Compute column widths for alignment
                        col_widths = [
                            max(len(h), len(v))
                            for h, v in zip(headers, row_values)
                        ]

                        # Re-format header row with proper alignment
                        aligned_header = "      | " + " | ".join(
                            h.ljust(w) for h, w in zip(headers, col_widths)
                        ) + " |"

                        # Replace the previous header line with aligned version
                        # (the last line we appended was the header)
                        out_lines[-1] = aligned_header

                        # Write the data row with matching alignment
                        data_line = "      | " + " | ".join(
                            v.ljust(w) for v, w in zip(row_values, col_widths)
                        ) + " |"
                        out_lines.append(data_line)
                        data_rows_replaced = True

                        if debug:
                            print(
                                f"[DEBUG] Scenario{current_scenario_idx} Examples backfilled: "
                                f"{dict(zip(headers, row_values))}"
                            )
                    else:
                        # No testdata for this scenario — keep original row
                        out_lines.append(line)
                        data_rows_replaced = True
                else:
                    # Additional data rows after first — skip them
                    # (we only emit one data row per scenario from testdata)
                    # If you later want multi-row examples, extend here
                    continue
                continue

        # Any non-pipe line after Examples ends the Examples block
        if in_examples and not stripped.startswith("|") and stripped:
            in_examples = False
            headers = []
            headers_line_seen = False

        out_lines.append(line)

    return "\n".join(out_lines).rstrip() + "\n"


# -------------------------------------------------------------------
# CLI
# -------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(
        description="Backfill .feature Examples tables from testdata JSONs"
    )
    ap.add_argument(
        "--feature",
        required=True,
        help="Path to the .feature file to patch",
    )
    ap.add_argument(
        "--testdata-dir",
        required=True,
        help="Directory containing <Suffix>_ScenarioN.json files",
    )
    ap.add_argument(
        "--scenario-suffix",
        required=True,
        help="Scenario suffix (e.g., DevLogintoApp)",
    )
    ap.add_argument("--debug", action="store_true")

    args = ap.parse_args()

    feature_path = Path(args.feature)
    testdata_dir = Path(args.testdata_dir)

    updated = backfill_feature(
        feature_path,
        testdata_dir,
        args.scenario_suffix,
        debug=args.debug,
    )

    feature_path.write_text(updated, encoding="utf-8")
    print(f"✔ Examples backfilled: {feature_path}")


if __name__ == "__main__":
    main()
