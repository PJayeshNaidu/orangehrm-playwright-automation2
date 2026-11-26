"""
Generate pairwise (AllPairs) combinations from an input test data JSON and emit enhanced test_data.json
along with a simple Cucumber loader.

Input format (test data values):
{
  "FieldA": ["A1","A2"],
  "FieldB": ["B1","B2","B3"],
  "FieldC": ["C1","C2"]
}

Output: <out>/test_data/test_data.json -> Array of objects with pairwise coverage
Also writes <out>/steps/support/test_data_loader.{ts|js}
"""
from __future__ import annotations

import argparse, itertools, json
from pathlib import Path
from typing import Dict, List, Tuple, Optional


def _resolve_project_path(project: Optional[str], p: Optional[str]) -> Optional[str]:
    if not project or not p:
        return p
    try:
        pp = Path(p)
        if pp.is_absolute():
            return p
    except Exception:
        return p
    ps = str(p).replace("\\", "/").lstrip("./")
    if ps in ("input", "artifacts", "out") or ps.startswith(("input/", "artifacts/", "out/")):
        return str(Path(project) / p)
    return p


# Greedy set cover over full cartesian candidates (practical for moderate sizes)

def _all_pairs_universe(fields: List[str], values: Dict[str, List]) -> List[Tuple[Tuple[int, object], Tuple[int, object]]]:
    pairs = []
    idx = {f: i for i, f in enumerate(fields)}
    for i in range(len(fields)):
        for j in range(i + 1, len(fields)):
            fi, fj = fields[i], fields[j]
            for vi in values[fi]:
                for vj in values[fj]:
                    pairs.append(((i, vi), (j, vj)))
    return pairs


def _row_pairs(fields: List[str], row: Dict[str, object]) -> List[Tuple[Tuple[int, object], Tuple[int, object]]]:
    res = []
    for i in range(len(fields)):
        for j in range(i + 1, len(fields)):
            res.append(((i, row[fields[i]]), (j, row[fields[j]])))
    return res


def _product_rows(fields: List[str], values: Dict[str, List]) -> List[Dict[str, object]]:
    lists = [values[f] for f in fields]
    rows = []
    for combo in itertools.product(*lists):
        rows.append({fields[i]: combo[i] for i in range(len(fields))})
    return rows


def _generate_pairwise(values: Dict[str, List]) -> List[Dict[str, object]]:
    fields = list(values.keys())
    if not fields:
        return []
    # Universe of all pairs
    U = set(_all_pairs_universe(fields, values))
    if not U:
        # 0 or 1 field -> just pick first values
        return [{f: (values[f][0] if values[f] else None) for f in fields}]
    # Candidates: full product (practical for moderate sizes)
    C = _product_rows(fields, values)
    # Precompute coverage per candidate
    coverage = [set(_row_pairs(fields, r)) for r in C]
    selected: List[Dict[str, object]] = []
    uncovered = set(U)
    while uncovered and C:
        # pick candidate that covers most uncovered pairs
        best_idx = None
        best_gain = -1
        for i, cov in enumerate(coverage):
            gain = len(cov & uncovered)
            if gain > best_gain:
                best_gain = gain
                best_idx = i
        if best_idx is None or best_gain <= 0:
            # Fallback: add one arbitrary row to make progress
            selected.append(C.pop())
            coverage.pop()
            continue
        selected.append(C.pop(best_idx))
        cov = coverage.pop(best_idx)
        uncovered -= cov
    # Ensure at least one row
    if not selected:
        selected = C[:1]
    return selected


def generate(input_json: str, out_dir: str, *, ts: bool = False) -> str:
    vals = json.loads(Path(input_json).read_text(encoding="utf-8"))
    if not isinstance(vals, dict):
        raise ValueError("Input must be an object mapping field -> array of values")
    # normalize to lists
    values: Dict[str, List] = {}
    for k, v in vals.items():
        if isinstance(v, list):
            values[k] = v
        else:
            values[k] = [v]
    cases = _generate_pairwise(values)
    out_root = Path(out_dir)
    td_dir = out_root / "test_data"
    sup_dir = out_root / "steps" / "support"
    td_dir.mkdir(parents=True, exist_ok=True)
    sup_dir.mkdir(parents=True, exist_ok=True)
    td_path = td_dir / "test_data.json"
    td_path.write_text(json.dumps(cases, indent=2), encoding="utf-8")
    # loader
    if ts:
        loader = (
            "import { Before } from '@cucumber/cucumber';\n"
            f"import testData from '../../test_data/test_data.json';\n"
            "Before(function() { (this as any).testData = testData; });\n"
        )
        (sup_dir / "test_data_loader.ts").write_text(loader, encoding="utf-8")
    else:
        loader = (
            "const { Before } = require('@cucumber/cucumber');\n"
            "const testData = require('../../test_data/test_data.json');\n"
            "Before(function() { this.testData = testData; });\n"
        )
        (sup_dir / "test_data_loader.js").write_text(loader, encoding="utf-8")
    print(f"\u2705 Wrote pairwise test data to {td_path}")
    return str(td_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Path to input test data values JSON (field -> array of values)")
    ap.add_argument("--out-dir", required=True, help="Root output directory; writes <out>/test_data/test_data.json and loader")
    ap.add_argument("--ts", action="store_true", help="Emit TypeScript loader")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    input_p = _resolve_project_path(project, args.input)
    out_dir_p = _resolve_project_path(project, args.out_dir)

    return generate(input_p, out_dir_p, ts=args.ts)


if __name__ == "__main__":
    main()

