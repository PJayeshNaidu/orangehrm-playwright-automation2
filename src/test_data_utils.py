"""
Utilities for extracting dynamic test data keys from TS/TC markdown and Gherkin features,
providing sensible default values, and merging/writing fixture JSON files.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

DATA_RE = re.compile(r"data:\s*([^\]]+)", re.IGNORECASE)
ANGLE_PLACEHOLDER_RE = re.compile(r"<([^>]+)>")


def normalize_key_name(raw: str) -> str:
    """Normalize a free-form placeholder or data label into a safe fixture key.
    - strips surrounding angle brackets if present
    - removes quotes/apostrophes
    - replaces whitespace and hyphens with underscores
    - collapses consecutive underscores and lowercases
    """
    s = (raw or "").strip()
    if not s:
        return s
    if s.startswith("<") and s.endswith(">"):
        s = s[1:-1].strip()
    s = s.replace("'", "").replace('"', "").replace("`", "")
    s = re.sub(r"\s+", "_", s)
    s = s.replace("-", "_")
    s = re.sub(r"__+", "_", s)
    return s.lower()


def _snake_from_alias(alias: str) -> str:
    s = alias.strip()
    # strip common prefixes
    s = re.sub(r"^(txt_|ddl_|btn_|lbl_|chk_|rad_)", "", s, flags=re.IGNORECASE)
    # split camel/snake/caps into snake
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = s.replace("-", "_").replace(" ", "_")
    s = re.sub(r"__+", "_", s)
    return s.lower()


def suggest_default_for_key(key: str, extracted_data: Optional[Dict[str, object]] = None) -> object:
    """Suggest a default value for a test data key.

    Args:
        key: The test data key name
        extracted_data: Optional dict of extracted values from Learn mode

    Returns:
        A suggested default value, preferring extracted data over hardcoded defaults
    """
    # PRIORITY 1: Check extracted data for exact match
    if extracted_data and key in extracted_data:
        return extracted_data[key]

    # PRIORITY 2: Check extracted data for semantic match
    # BUT: Don't match if the key has a case/variant suffix; these usually
    # represent distinct scenario variants and should not reuse values from
    # other cases.
    if extracted_data:
        k_lower = key.lower()

        # Extract case/variant number from key if present (e.g., "amount_case3" -> 3)
        import re
        case_match = re.search(r'_case(\d+)$|_(\d+)$', k_lower)
        if case_match:
            # For keys like amount_case2 / amount_case3, only match if extracted
            # data has an explicit key with the same suffix (e.g., amount_2).
            case_suffix = case_match.group(1) or case_match.group(2)
            base_key = re.sub(r'_case\d+$|_\d+$', '', k_lower)

            for ext_key, ext_val in extracted_data.items():
                ext_lower = ext_key.lower()
                ext_case = re.search(r'(?:_case(\d+)|_(\d+))$', ext_lower)
                if not ext_case:
                    continue
                ext_suffix = ext_case.group(1) or ext_case.group(2)
                ext_base = re.sub(r'(?:_case\d+|_\d+)$', '', ext_lower)
                if ext_suffix == case_suffix and ext_base == base_key:
                    return ext_val
            # If no explicit per-case value exists, do NOT fall back to other
            # cases; let this key fall through to hardcoded defaults.
        else:
            # No case number - try substring/semantic matching
            for ext_key, ext_val in extracted_data.items():
                ext_lower = ext_key.lower()
                # Match if either key contains the other (e.g., "username" matches "valid_username")
                if ext_lower in k_lower or k_lower in ext_lower:
                    return ext_val

    # PRIORITY 3: Hardcoded defaults (app-agnostic)
    k = key.lower()
    # opinionated defaults for common keys
    if "username" in k or k.startswith("valid_user"):
        return "test.user"
    if "password" in k or k.endswith("_password"):
        return "Secretp@55"
    # keep the rest generic to remain application-agnostic
    if k.startswith("valid_"):
        return "ok"
    if k.startswith("invalid_"):
        return "INVALID"
    return "changeme"


def suggest_default_for_alias(alias: str) -> object:
    base = _snake_from_alias(alias)
    return suggest_default_for_key(base)


def extract_keys_from_tstc(tstc_text: str) -> Set[str]:
    """Return normalized keys found after 'data:' in enriched TS/TC markdown.
    Numeric constants are ignored; free-form labels are normalized to safe keys."""
    keys: Set[str] = set()
    for m in DATA_RE.finditer(tstc_text or ""):
        raw = (m.group(1) or "").strip()
        if not raw:
            continue
        # ignore pure numerics (constants such as "5000" or "12")
        if re.fullmatch(r"\d+(?:\.\d+)?", raw):
            continue
        keys.add(normalize_key_name(raw))
    return keys


def extract_placeholders_from_features(features_text: str) -> Set[str]:
    keys: Set[str] = set()
    for m in ANGLE_PLACEHOLDER_RE.finditer(features_text or ""):
        keys.add(normalize_key_name(m.group(1)))
    return keys


def merge_fixture(existing: Optional[Dict[str, object]], new_data: Dict[str, object], *, prefer_new: bool = False) -> Dict[str, object]:
    """Merge two fixture dictionaries.

    - When prefer_new is False (default): preserve existing non-empty values and
      only fill in missing/"empty" ones. This is appropriate when callers are
      supplying generic defaults (e.g. from stepdefs/POM/spec generators).
    - When prefer_new is True: values from new_data always override existing
      ones. This is appropriate when applying Learn/Model extracted data, which
      should be treated as the source of truth.
    """
    base = dict(existing or {})
    if prefer_new:
        for k, v in new_data.items():
            base[k] = v
        return base

    for k, v in new_data.items():
        # do not overwrite existing non-empty values
        if k in base:
            try:
                if isinstance(base[k], (str, list, dict)) and base[k]:
                    continue
                if isinstance(base[k], (int, float)):
                    # keep existing numeric if non-zero
                    if base[k] != 0:
                        continue
            except Exception:
                pass
        base[k] = v
    return base


def write_fixture(path: str | Path, data: Dict[str, object], *, prefer_new: bool = False) -> None:
    """Write a fixture JSON file, merging with any existing file on disk.

    - When prefer_new is False (default): existing non-empty values win; this is
      suitable for generators that only provide fallback defaults.
    - When prefer_new is True: new values win and overwrite existing ones; this
      is used when applying Learn/Model extracted test data.
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    merged = data
    if p.exists():
        try:
            existing = json.loads(p.read_text(encoding="utf-8"))
            merged = merge_fixture(existing, data, prefer_new=prefer_new)
        except Exception:
            pass
    p.write_text(json.dumps(merged, indent=2), encoding="utf-8")


def make_fixture_from_keys(keys: Iterable[str], extracted_data: Optional[Dict[str, object]] = None) -> Dict[str, object]:
    """Create a fixture dictionary from a set of keys, using extracted data when available.

    Args:
        keys: Iterable of test data key names
        extracted_data: Optional dict of extracted values from Learn mode

    Returns:
        Dictionary mapping keys to suggested default values
    """
    out: Dict[str, object] = {}
    for k in keys:
        out[k] = suggest_default_for_key(k, extracted_data)
    return out


def collect_feature_files(path: str | Path) -> List[Path]:
    p = Path(path)
    if p.is_file() and p.suffix.lower() == ".feature":
        return [p]
    return list(p.rglob("*.feature"))

