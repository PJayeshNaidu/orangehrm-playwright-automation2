#!/usr/bin/env python3
"""Write a structural example inventory without granting semantic approval."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feature", required=True, type=Path)
    parser.add_argument("--raw", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--semantic-review", type=Path)
    parser.add_argument("--corrections", type=Path)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    findings = ["This starter tool checks files only; use the full framework validator for semantic review."]
    hashes = {}
    for name, file in (("feature", args.feature), ("raw", args.raw), ("report", args.report)):
        if not file.is_file():
            findings.append("Missing input: {}".format(name))
            continue
        data = file.read_bytes()
        hashes[name] = hashlib.sha256(data).hexdigest()
        if name != "feature":
            try:
                content = json.loads(data.decode("utf-8-sig"))
                if name == "raw" and not isinstance(content.get("events"), list):
                    findings.append("Raw input must contain an events array.")
            except (ValueError, AttributeError):
                findings.append("Invalid JSON object: {}".format(name))
    if args.semantic_review:
        findings.append("A supplied semantic review cannot be approved by this example tool.")
    if args.corrections:
        findings.append("Correction audit semantics are not evaluated by this example tool.")
    if args.run:
        findings.append("Browser execution is unavailable through this non-approving example tool.")
    result = {
        "status": "review_pending",
        "tool_scope": "scaffold_structure_only",
        "semantic_review_completed": False,
        "browser_executed": False,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "input_hashes": hashes,
        "findings": findings,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("review_pending: structural example saved; execution readiness has not been granted")
    return 2


if __name__ == "__main__":
    sys.exit(main())

