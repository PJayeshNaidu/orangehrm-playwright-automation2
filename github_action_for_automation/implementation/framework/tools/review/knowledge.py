#!/usr/bin/env python3
"""Search the starter database's synthetic review notes without changing it."""

import argparse
import json
from pathlib import Path
import sqlite3
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--database", type=Path, default=Path(__file__).resolve().parents[2] / "validation" / "knowledge.sqlite")
    args = parser.parse_args()
    database = args.database.resolve()
    if not database.is_file():
        print("Starter knowledge database is missing: {}".format(database), file=sys.stderr)
        return 1
    with sqlite3.connect(database.as_uri() + "?mode=ro", uri=True) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            "SELECT environment, scenario, status, note FROM review_notes WHERE instr(lower(note), lower(?)) > 0 ORDER BY environment, scenario",
            (args.query,),
        ).fetchall()
    result = {"scope": "synthetic_scaffold_notes", "query": args.query, "results": [dict(row) for row in rows]}
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

