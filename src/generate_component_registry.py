"""
Generate or update a reusable component registry JSON by analyzing an input folder.

- Scans for locator JSONs (slim_context.json / navigation_locator.json-like) under --input-dir
  and extracts components from locator.pages[*].controls.
- Merges into an existing registry JSON if present (after creating a timestamped backup),
  or creates a new registry if none exists.
- Preserves existing fields; fills missing fields using heuristics.

Registry schema (minimal subset used here):
{
  "version": "1.0.0",
  "metadata": {
    "app": "...",
    "updatedAt": "ISO-8601",
    "updatedBy": "system"
  },
  "components": {
    "ui": {
      "<component_key>": {
        "type": "input|select|radio|checkbox|button|grid|table|modal|fileUpload|datePicker",
        "screen": "string",
        "description": "string",
        "locators": {"css": "string", "xpath": "string"},
        "gherkinTemplate": ["string"],
        "testData": {"...": "..."}
      }
    }
  },
  "conventions": { ... }
}
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


# Project-relative path resolution: only prefix paths under input/, artifacts/, or out/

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


def _is_locator_json(data: Dict[str, Any]) -> bool:
    """Accept either bundle form {"locator": {"pages": {...}}} or plain {"pages": {...}}."""
    if not isinstance(data, dict):
        return False
    if isinstance(data.get("pages"), dict):
        return True
    loc = data.get("locator")
    return isinstance(loc, dict) and isinstance(loc.get("pages"), dict)


def _iter_locator_files(root: Path) -> List[Path]:
    files: List[Path] = []
    for p in root.rglob("*.json"):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if _is_locator_json(data):
            files.append(p)
    return files


def _selector_kind(sel: str) -> str:
    s = (sel or "").strip()
    if not s:
        return "css"
    if s.startswith("//") or s.startswith("(//"):
        return "xpath"
    return "css"


_TYPE_MAP = {
    "textbox": "input",
    "password": "input",
    "dropdown": "select",
    "select": "select",
    "button": "button",
    "checkbox": "checkbox",
    "radio": "radio",
    "date": "datePicker",
    "datepicker": "datePicker",
    "grid": "grid",
    "table": "table",
    "modal": "modal",
    "file": "fileUpload",
    "fileupload": "fileUpload",
    "link": "link",
    "anchor": "link",
    "hover": "hover",
}


def _infer_type(alias: str, control_type: str | None) -> str:
    ct = (control_type or "").lower()
    if ct in _TYPE_MAP:
        return _TYPE_MAP[ct]
    # Prefix heuristics
    al = (alias or "").lower()
    if al.startswith("txt_"):
        return "input"
    if al.startswith("ddl_"):
        return "select"
    if al.startswith("btn_"):
        return "button"
    if al.startswith("lnk_"):
        return "link"
    if al.startswith("hov_"):
        return "hover"
    if al.startswith("chk_"):
        return "checkbox"
    if al.startswith("rad_") or al.startswith("rdo_"):
        return "radio"
    if al.startswith("date_"):
        return "datePicker"
    if al.startswith("tbl_"):
        return "table"
    if al.startswith("grd_"):
        return "grid"
    return "input"


def _default_templates(alias: str, ctype: str) -> List[str]:
    a = alias
    if ctype == "input":
        return [f"When I fill '{a}' with '<value>'", f"Then '{a}' should have value '<value>'"]
    if ctype == "select":
        return [f"When I select '<value>' in '{a}'"]
    if ctype == "button":
        return [f"When I click '{a}'"]
    if ctype == "checkbox":
        return [f"When I check '{a}'", f"When I uncheck '{a}'"]
    if ctype == "radio":
        return [f"When I select radio '{a}'"]
    if ctype == "datePicker":
        return [f"When I set date '{a}' to '<yyyy-mm-dd>'"]
    if ctype == "link":
        return [f"When I click '{a}'"]
    if ctype == "hover":
        return [f"When I hover over '{a}'"]
    if ctype in ("table", "grid"):
        return [f"Then I see a row in '{a}' with '<criteria>'"]
    if ctype == "modal":
        return [f"Then I should see '{a}' modal"]
    if ctype == "fileUpload":
        return [f"When I upload file '<path>' to '{a}'"]
    return [f"When I interact with '{a}'"]


def _heuristic_test_data(alias: str, ctype: str) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    if ctype == "input":
        if re.search("amount", alias, re.IGNORECASE):
            out["amount"] = 100
        if re.search("name", alias, re.IGNORECASE):
            out["fundName"] = "Sample"
    if ctype == "datePicker":
        out["date"] = "2025-01-01"
    return out


@dataclass
class ExtractedComponent:
    key: str
    data: Dict[str, Any]


def _extract_from_locator(path: Path) -> List[ExtractedComponent]:
    data = json.loads(path.read_text(encoding="utf-8"))
    root = data.get("locator") if "locator" in data else data
    pages = (root.get("pages") or {})
    comps: List[ExtractedComponent] = []
    for page, pobj in pages.items():
        controls = (pobj or {}).get("controls", {}) or {}
        for alias, c in controls.items():
            ctype = _infer_type(alias, (c or {}).get("type"))
            sel = (c or {}).get("locator") or ""
            kind = _selector_kind(sel)
            locs = {kind: sel} if sel and sel != "PLACEHOLDER" else {}
            desc = f"Auto-generated from {path.name} (page {page})"
            item = {
                "type": ctype,
                "screen": page,
                "description": desc,
                "locators": locs,
                "gherkinTemplate": _default_templates(alias, ctype),
                "testData": _heuristic_test_data(alias, ctype),
            }
            comps.append(ExtractedComponent(key=alias, data=item))
    return comps


# ---- Code scanning (POM, step defs, utils) ----
CLASS_RE = re.compile(r"class\s+([A-Za-z0-9_]+)")
GETTER_RE = re.compile(r"get\s+([A-Za-z0-9_]+)\s*\(")
GETTER_LOCATOR_RE = re.compile(r"get\s+([A-Za-z0-9_]+)\s*\(\)\s*{[^}]*?return\s+this\.page\.locator\(\s*([^)]+?)\s*\)\s*;?\s*}", re.DOTALL)
METHOD_RE = {
    "fill": re.compile(r"(?:async\s+)?(fill_[A-Za-z0-9_]+)\s*\("),
    "click": re.compile(r"(?:async\s+)?(click_[A-Za-z0-9_]+)\s*\("),
    "select": re.compile(r"(?:async\s+)?(select_[A-Za-z0-9_]+)\s*\("),
}


def _extract_from_pom_js(path: Path) -> Dict[str, Dict[str, Any]]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return {}
    if "class " not in text:
        return {}
    m = CLASS_RE.search(text)
    page = m.group(1) if m else path.stem
    getters = set(GETTER_RE.findall(text))

    fills = [m.group(1) for m in METHOD_RE["fill"].finditer(text)]
    clicks = [m.group(1) for m in METHOD_RE["click"].finditer(text)]
    selects = [m.group(1) for m in METHOD_RE["select"].finditer(text)]

    updates: Dict[str, Dict[str, Any]] = {}

    def alias_from(method: str, prefix: str) -> str:
        return method[len(prefix)+1:] if method.startswith(prefix + "_") else method

    # Methods
    for mname in fills:
        alias = alias_from(mname, "fill")
        upd = updates.setdefault(alias, {"screen": page, "playwright": {"methods": {}}, "pom": {}})
        upd["playwright"]["methods"].setdefault("setter", mname)
    for mname in selects:
        alias = alias_from(mname, "select")
        upd = updates.setdefault(alias, {"screen": page, "playwright": {"methods": {}}, "pom": {}})
        upd["playwright"]["methods"].setdefault("setter", mname)
    for mname in clicks:
        alias = alias_from(mname, "click")
        upd = updates.setdefault(alias, {"screen": page, "playwright": {"methods": {}}, "pom": {}})
        upd["pom"].setdefault("method", mname)

    # Getters → ensure screen and try extract locator literal
    for alias in getters:
        upd = updates.setdefault(alias, {"screen": page, "playwright": {"methods": {}}, "pom": {}})
    for mg in GETTER_LOCATOR_RE.finditer(text):
        alias = mg.group(1)
        expr = mg.group(2).strip()
        # Try to capture string literal from locator(arg)
        lit = None
        mstr = re.match(r'^(\"|\'|`)\s*(.*?)\s*\1$', expr, flags=re.DOTALL)
        if mstr:
            lit = mstr.group(2)

        if lit:
            kind = _selector_kind(lit)
            upd = updates.setdefault(alias, {"screen": page, "playwright": {"methods": {}}, "pom": {}})
            locs = upd.setdefault("locators", {})
            locs.setdefault(kind, lit)

    return updates


STEP_REGEX_RE = re.compile(r"(?:Given|When|Then)\s*\(\s*/(.+?)/[gimuy]*\s*,", re.IGNORECASE | re.DOTALL)
EXPORTS_OBJ_RE = re.compile(r"module\\.exports\s*=\s*{(.*?)}", re.DOTALL)
EXPORTS_DOT_RE = re.compile(r"exports\\.([A-Za-z_][A-Za-z0-9_]*)\s*=")
STEP_STRING_RE = re.compile(r'(?:Given|When|Then)\s*\(\s*(["\'])(.+?)\1\s*,', re.IGNORECASE | re.DOTALL)
EXPORTS_ES_FUNC_RE = re.compile(r'export\s+(?:async\s+)?function\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(')
EXPORTS_ES_CONST_RE = re.compile(r'export\s+(?:const|let|var)\s+([A-Za-z_][A-Za-z0-9_]*)\s*=')
EXPORTS_ES_NAMED_RE = re.compile(r'export\s*{\s*([^}]+)\s*}', re.DOTALL)


# ---- Feature scanning (phrasing + placeholders) ----
PLACEHOLDER_RE = re.compile(r"<([A-Za-z0-9_]+)>")
FEAT_FILL_RE = re.compile(r'I\s+(?:enter|type|fill)\s+\"(.+?)\"\s+(?:into)\s+\"([A-Za-z0-9_]+)\"', re.IGNORECASE)
FEAT_SELECT_RE = re.compile(r'I\s+(?:select|selectOption)\s+\"(.+?)\"\s+(?:in)\s+\"([A-Za-z0-9_]+)\"', re.IGNORECASE)
FEAT_CLICK_RE = re.compile(r'I\s+click\s+\"([A-Za-z0-9_]+)\"', re.IGNORECASE)
FEAT_SEE_RE = re.compile(r'I\s+(?:should\s+see|expectVisible)\s+\"([A-Za-z0-9_]+)\"', re.IGNORECASE)


def _extract_from_features(root: Path):
    alias_templates: Dict[str, List[str]] = {}
    td_keys: set[str] = set()
    for fp in root.rglob("*.feature"):
        try:
            text = fp.read_text(encoding="utf-8")
        except Exception:
            continue
        for line in text.splitlines():
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            # collect placeholders
            for k in PLACEHOLDER_RE.findall(s):
                if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", k):
                    td_keys.add(k)
            # map common step phrasings to alias-specific templates
            m = FEAT_FILL_RE.search(s)
            if m:
                alias = m.group(2)
                t = f"When I fill '<value>' into '{alias}'"
                alias_templates.setdefault(alias, [])
                if t not in alias_templates[alias]:
                    alias_templates[alias].append(t)
                continue
            m = FEAT_SELECT_RE.search(s)
            if m:
                alias = m.group(2)
                t = f"When I select '<value>' in '{alias}'"
                alias_templates.setdefault(alias, [])
                if t not in alias_templates[alias]:
                    alias_templates[alias].append(t)
                continue
            m = FEAT_CLICK_RE.search(s)
            if m:
                alias = m.group(1)
                t = f"When I click '{alias}'"
                alias_templates.setdefault(alias, [])
                if t not in alias_templates[alias]:
                    alias_templates[alias].append(t)
                continue
            m = FEAT_SEE_RE.search(s)
            if m:
                alias = m.group(1)
                t = f"Then I should see '{alias}'"
                alias_templates.setdefault(alias, [])
                if t not in alias_templates[alias]:
                    alias_templates[alias].append(t)
                continue
    return alias_templates, td_keys


def _extract_fixture_keys(path: Path) -> List[str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    if isinstance(data, dict):
        return [k for k in data.keys() if isinstance(k, str)]
    return []



def _extract_step_patterns_js(path: Path) -> List[str]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return []
    patterns = []
    # Regex-based step definitions: Given(/regex/, ...)
    for m in STEP_REGEX_RE.finditer(text):
        pat = m.group(1).strip()
        if pat:
            patterns.append(pat)
    # String-literal step definitions: When("pattern", ...)
    for ms in STEP_STRING_RE.finditer(text):
        lit = ms.group(2).strip()
        if lit:
            patterns.append(lit)
    return patterns


def _extract_utils_functions_js(path: Path) -> List[str]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return []
    funcs: set[str] = set()
    # CommonJS: module.exports = { ... }
    for m in EXPORTS_OBJ_RE.finditer(text):
        inside = m.group(1)
        # keys like foo: ..., or shorthand 'foo,'
        for k in re.findall(r"([A-Za-z_][A-Za-z0-9_]*)\s*:", inside):
            funcs.add(k)
        for k in re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*,", inside):
            funcs.add(k)
    # CommonJS: exports.foo = ...
    for m in EXPORTS_DOT_RE.finditer(text):
        funcs.add(m.group(1))
    # ESM: export function foo() {}
    for m in EXPORTS_ES_FUNC_RE.finditer(text):
        funcs.add(m.group(1))
    # ESM: export const foo = ...
    for m in EXPORTS_ES_CONST_RE.finditer(text):
        funcs.add(m.group(1))
    # ESM: export { foo, bar as baz }
    for m in EXPORTS_ES_NAMED_RE.finditer(text):
        names = m.group(1)
        for part in names.split(','):
            name = part.strip()
            if not name:
                continue
            # strip possible "as alias"
            name = name.split(' as ')[0].strip()
            if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name):
                funcs.add(name)
    return sorted(funcs)


def _scan_code(root: Path):
    alias_updates: Dict[str, Dict[str, Any]] = {}
    step_patterns: set[str] = set()
    util_funcs: set[str] = set()
    for pattern in ("*.js", "*.ts"):
        for fp in root.rglob(pattern):
            # POM
            upd = _extract_from_pom_js(fp)
            for alias, u in upd.items():
                cur = alias_updates.get(alias, {"screen": u.get("screen"), "playwright": {"methods": {}}, "pom": {}})
                # screen
                if not cur.get("screen"):
                    cur["screen"] = u.get("screen")
                # playwright methods
                pm = cur.setdefault("playwright", {}).setdefault("methods", {})
                for k, v in (u.get("playwright", {}).get("methods", {}) or {}).items():
                    pm.setdefault(k, v)
                # pom method
                if u.get("pom", {}).get("method") and not cur.get("pom", {}).get("method"):
                    cur.setdefault("pom", {})["method"] = u["pom"]["method"]
                alias_updates[alias] = cur
            # Steps
            for pat in _extract_step_patterns_js(fp):
                step_patterns.add(pat)
            # Utils
            for fn in _extract_utils_functions_js(fp):
                util_funcs.add(fn)
    return alias_updates, step_patterns, util_funcs

# ---- Code capture for reuse (steps, POMs, components, fixtures) ----
STEP_HEADER_RE = re.compile(r'(?:^|\n)\s*(?P<kw>Given|When|Then|And|But|defineStep)\s*\(\s*(?P<pat>/(?:\\.|[^/])+/[a-z]*|"(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\')\s*,', re.MULTILINE)


def _file_language(path: Path) -> str:
    sfx = path.suffix.lower()
    if sfx == ".ts":
        return "ts"
    if sfx == ".json":
        return "json"
    return "js"


def _normalize_step_pat(pat: str) -> tuple[str, str]:
    """Return (patternType, normalizedPattern) where patternType in {"regex","string"}."""
    if pat.startswith("/"):
        last = pat.rfind("/")
        core = pat[1:last] if last > 1 else pat.strip("/ ")
        return ("regex", core.strip())
    if (pat.startswith('"') and pat.endswith('"')) or (pat.startswith("'") and pat.endswith("'")):
        return ("string", pat[1:-1])
    return ("string", pat)


def _find_block_end_for_steps(code: str, start_pos: int) -> int:
    i = code.find("{", start_pos)
    if i == -1:
        j = code.find(");", start_pos)
        return j + 2 if j != -1 else len(code)
    depth = 1
    j = i + 1
    in_str: str | None = None
    esc = False
    while j < len(code):
        ch = code[j]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == in_str:
                in_str = None
        else:
            if ch in ("'", '"', "`"):
                in_str = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    k = code.find(");", j)
                    if k != -1:
                        return k + 2
                    return j + 1
        j += 1
    return len(code)


def _extract_step_blocks(path: Path) -> List[Dict[str, Any]]:
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return []
    blocks: List[Dict[str, Any]] = []
    for m in STEP_HEADER_RE.finditer(text):
        kw = m.group("kw")
        pat_raw = m.group("pat")
        ptype, patt = _normalize_step_pat(pat_raw)
        start = m.start()
        end = _find_block_end_for_steps(text, m.end())
        blocks.append({
            "keyword": kw,
            "patternType": ptype,
            "pattern": patt,
            "language": _file_language(path),
            "source": str(path),
            "start": start,
            "end": end,
            "code": text[start:end],
        })
    return blocks



def _ensure_defaults(reg: Dict[str, Any]) -> Dict[str, Any]:
    reg.setdefault("version", "1.0.0")
    reg.setdefault("metadata", {})
    reg["metadata"].setdefault("app", "UNKNOWN_APP")
    reg["metadata"]["updatedAt"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    reg["metadata"]["updatedBy"] = "system"
    reg.setdefault("components", {})
    reg["components"].setdefault("ui", {})
    reg.setdefault("conventions", {})
    reg["conventions"].setdefault("naming", {"ui": "camelCase", "workflow": "PascalCase", "stepDef": "snake_case", "pom": "PascalCase"})
    reg["conventions"].setdefault("folderStructure", {"pages": "pages/", "workflows": "workflows/", "components": "components/", "fixtures": "fixtures/"})
    return reg


def _merge_component(existing: Dict[str, Any], incoming: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(existing or {})
    # Do not clobber existing type/screen/description; only fill if missing.
    for k in ("type", "screen", "description"):
        if not out.get(k):
            v = incoming.get(k)
            if v:
                out[k] = v
    # Locators: merge, prefer existing values if both present.
    loc_out = dict(out.get("locators") or {})
    for lk, lv in (incoming.get("locators") or {}).items():
        if lk not in loc_out or not loc_out.get(lk):
            loc_out[lk] = lv
    out["locators"] = loc_out
    # gherkinTemplate: union while preserving order
    gt_existing = list(out.get("gherkinTemplate") or [])
    for t in (incoming.get("gherkinTemplate") or []):
        if t not in gt_existing:
            gt_existing.append(t)
    out["gherkinTemplate"] = gt_existing
    # testData: fill missing keys only
    td = dict(out.get("testData") or {})
    for k, v in (incoming.get("testData") or {}).items():
        if k not in td:
            td[k] = v
    out["testData"] = td
    # playwright.methods: shallow fill
    inc_pm = ((incoming.get("playwright") or {}).get("methods") or {})
    if inc_pm:
        pm = out.setdefault("playwright", {}).setdefault("methods", {})
        for k, v in inc_pm.items():
            if not pm.get(k):
                pm[k] = v
    # pom.method: fill once
    inc_pom = incoming.get("pom") or {}
    if inc_pom.get("method") and not ((out.get("pom") or {}).get("method")):
        out.setdefault("pom", {})["method"] = inc_pom["method"]
    # per-component step definition patterns (optional)
    inc_sd = ((incoming.get("stepDefinitions") or {}).get("regexPatterns") or [])
    if inc_sd:
        sd = out.setdefault("stepDefinitions", {})
        rp = sd.setdefault("regexPatterns", [])
        for pat in inc_sd:
            if pat not in rp:
                rp.append(pat)
    return out


def generate(input_dir: str, registry_path: str, *, mode: str = "merge", backup: bool = True, stepdefs_dir: str | None = None, pom_dir: str | None = None, utils_dir: str | None = None, features_dir: str | None = None, fixtures: str | None = None, components_dir: str | None = None, ui_components_dir: str | None = None, fixtures_code_dir: str | None = None, helpers_dir: str | None = None) -> str:
    root = Path(input_dir)
    if not root.exists():
        raise FileNotFoundError(f"Input directory not found: {input_dir}")

    # Aggregate components from all locator JSON files
    extracted: List[ExtractedComponent] = []
    for p in _iter_locator_files(root):
        extracted.extend(_extract_from_locator(p))

    # Load or initialize registry
    reg_path = Path(registry_path)
    if reg_path.exists() and mode.lower() != "create":
        existing = json.loads(reg_path.read_text(encoding="utf-8"))
    else:
        existing = {"version": "1.0.0", "metadata": {}, "components": {"ui": {}}, "conventions": {}}

    existing = _ensure_defaults(existing)

    # Backup current registry if present
    if reg_path.exists() and backup:
        ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        backup_path = reg_path.with_name(f"{reg_path.stem}.bak.{ts}{reg_path.suffix}")
        shutil.copy2(reg_path, backup_path)
        print(f"🔁 Backup created: {backup_path}")

    ui = existing.setdefault("components", {}).setdefault("ui", {})

    # Merge extracted components from locator JSONs
    for comp in extracted:
        key = comp.key
        data = comp.data
        # Handle key collisions across different screens
        if key in ui and ui[key].get("screen") != data.get("screen"):
            key = f"{data.get('screen')}.{key}"
        if key in ui:
            ui[key] = _merge_component(ui[key], data)
        else:
            ui[key] = data

    # Additionally scan code (POMs, step definitions, utils) in provided directories
    scan_dirs: set[Path] = {root}
    if stepdefs_dir:
        sd_path = Path(stepdefs_dir)
        if sd_path.exists():
            scan_dirs.add(sd_path)
    if pom_dir:
        pd_path = Path(pom_dir)
        if pd_path.exists():
            scan_dirs.add(pd_path)
    if utils_dir:
        ud_path = Path(utils_dir)
        if ud_path.exists():
            scan_dirs.add(ud_path)
    if helpers_dir:
        h_path = Path(helpers_dir)
        if h_path.exists():
            scan_dirs.add(h_path)

    # Build code libraries for reuse: steps, POMs, components, ui_components, fixtures, utils, helpers
    libraries: Dict[str, Any] = {"steps": [], "poms": [], "components": [], "ui_components": [], "fixtures": [], "utils": [], "helpers": []}

    # Steps library (capture full code blocks)
    seen_steps: set[str] = set()
    if stepdefs_dir:
        sdir = Path(stepdefs_dir)
        if sdir.exists():
            for pattern in ("*.ts", "*.js"):
                for fp in sdir.rglob(pattern):
                    for blk in _extract_step_blocks(fp):
                        k = f"{blk['keyword']}|{blk['patternType']}|{blk['pattern']}"
                        if k in seen_steps:
                            continue
                        seen_steps.add(k)
                        libraries["steps"].append({
                            "keyword": blk["keyword"],
                            "patternType": blk["patternType"],
                            "pattern": blk["pattern"],
                            "language": blk["language"],
                            "source": blk["source"],
                            "code": blk["code"],
                        })

    # POM library (store entire file modules)
    if pom_dir:
        pdir = Path(pom_dir)
        if pdir.exists():
            for pattern in ("*.ts", "*.js"):
                for fp in pdir.rglob(pattern):
                    try:
                        code = fp.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    classes = re.findall(r"export\s+class\s+([A-Za-z_][A-Za-z0-9_]*)", code)
                    libraries["poms"].append({
                        "language": _file_language(fp),
                        "source": str(fp),
                        "classes": classes,
                        "code": code,
                    })

    # Components library (optional directory of reusable helpers)
    if components_dir:
        cdir = Path(components_dir)
        if cdir.exists():
            for pattern in ("*.ts", "*.js"):
                for fp in cdir.rglob(pattern):
                    try:
                        code = fp.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    libraries["components"].append({
                        "language": _file_language(fp),
                        "source": str(fp),
                        "module": fp.stem,
                        "code": code,
                    })

    # UI Components library (optional directory of reusable UI components)
    if ui_components_dir:
        ucdir = Path(ui_components_dir)
        if ucdir.exists():
            for pattern in ("*.ts", "*.js"):
                for fp in ucdir.rglob(pattern):
                    try:
                        code = fp.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    libraries["ui_components"].append({
                        "language": _file_language(fp),
                        "source": str(fp),
                        "component": fp.stem,
                        "code": code,
                    })

    # Utils library (optional directory of utility functions)
    if utils_dir:
        udir = Path(utils_dir)
        if udir.exists():
            for pattern in ("*.ts", "*.js"):
                for fp in udir.rglob(pattern):
                    try:
                        code = fp.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    libraries["utils"].append({
                        "language": _file_language(fp),
                        "source": str(fp),
                        "module": fp.stem,
                        "code": code,
                    })

    # Helpers library (optional directory of helpers)
    if helpers_dir:
        hdir = Path(helpers_dir)
        if hdir.exists():
            for pattern in ("*.ts", "*.js"):
                for fp in hdir.rglob(pattern):
                    try:
                        code = fp.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    libraries["helpers"].append({
                        "language": _file_language(fp),
                        "source": str(fp),
                        "module": fp.stem,
                        "code": code,
                    })

    # Fixtures library (support code and/or JSON)
    if fixtures_code_dir:
        fdir = Path(fixtures_code_dir)
        if fdir.exists():
            for pattern in ("*.ts", "*.js", "*.json"):
                for fp in fdir.rglob(pattern):
                    try:
                        code = fp.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    ftype = "json" if fp.suffix.lower() == ".json" else ("cucumber-support" if "support" in str(fp).lower() else "fixture")
                    libraries["fixtures"].append({
                        "name": fp.stem,
                        "language": _file_language(fp),
                        "type": ftype,
                        "source": str(fp),
                        "code": code,
                    })
    # Single JSON fixtures file provided
    if fixtures:
        jf = Path(fixtures)
        if jf.exists():
            try:
                code = jf.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                code = ""
            libraries["fixtures"].append({
                "name": jf.stem,
                "language": "json",
                "type": "json",
                "source": str(jf),
                "code": code,
            })

    all_alias_updates: Dict[str, Dict[str, Any]] = {}
    all_patterns: set[str] = set()
    all_utils: set[str] = set()
    for d in scan_dirs:
        alias_updates, step_patterns, util_funcs = _scan_code(d)
        for alias, upd in alias_updates.items():
            cur = all_alias_updates.get(alias)
            if not cur:
                all_alias_updates[alias] = upd
            else:
                all_alias_updates[alias] = _merge_component(cur, upd)
        all_patterns.update(step_patterns)
        all_utils.update(util_funcs)

    # Merge alias updates inferred from POMs
    for alias, upd in all_alias_updates.items():
        key = alias
        if key in ui and ui[key].get("screen") and upd.get("screen") and ui[key]["screen"] != upd["screen"]:
            key = f"{upd.get('screen')}.{key}"
        if key in ui:
            ui[key] = _merge_component(ui[key], upd)
        else:
            ui[key] = upd

    # Conventions: step definition patterns and utils
    conv = existing.setdefault("conventions", {})
    sd = conv.setdefault("stepDefinitions", {})
    patt = sd.setdefault("patterns", [])
    for p in sorted(all_patterns):
        if p not in patt:
            patt.append(p)
    utils = conv.setdefault("utils", {})
    fn_list = utils.setdefault("functions", [])
    for fn in sorted(all_utils):
        if fn not in fn_list:
            fn_list.append(fn)

    # Map discovered step patterns to per-alias buckets when the alias appears in the pattern text
    if all_patterns:
        for key in list(ui.keys()):
            alias_name = key.split(".")[-1]
            matching = [p for p in all_patterns if alias_name in p]
            if matching:
                sda = ui[key].setdefault("stepDefinitions", {})
                rp = sda.setdefault("regexPatterns", [])
                for pat in matching:
                    if pat not in rp:
                        rp.append(pat)


    # Ingest feature phrasing and placeholders
    if features_dir:
        fdir = Path(features_dir)
        if fdir.exists():
            alias_tmpls, td_keys = _extract_from_features(fdir)
            # attach templates per alias
            for alias, tmpls in alias_tmpls.items():
                incoming = {"gherkinTemplate": tmpls}
                if alias in ui:
                    ui[alias] = _merge_component(ui[alias], incoming)
                else:
                    ui[alias] = incoming
            # record test data keys under conventions
            if td_keys:
                tdk = conv.setdefault("testDataKeys", [])
                for k in sorted(td_keys):
                    if k not in tdk:
                        tdk.append(k)
    # Ingest fixture keys
    if fixtures:
        fpath = Path(fixtures)
        if fpath.exists():
            keys = _extract_fixture_keys(fpath)
            if keys:
                tdk = conv.setdefault("testDataKeys", [])
                for k in keys:
                    if k not in tdk:
                        tdk.append(k)


    # Update metadata and write
    existing = _ensure_defaults(existing)
    existing["libraries"] = libraries

    # Record last scan inputs for downstream tools (spec generator can reuse POM dir, etc.)
    try:
        meta = existing.setdefault("metadata", {})
        last: Dict[str, Any] = {}
        if input_dir:
            last["inputDir"] = str(Path(input_dir).resolve())
        if stepdefs_dir:
            last["stepdefsDir"] = str(Path(stepdefs_dir).resolve())
        if pom_dir:
            last["pomDir"] = str(Path(pom_dir).resolve())
        if utils_dir:
            last["utilsDir"] = str(Path(utils_dir).resolve())
        if features_dir:
            last["featuresDir"] = str(Path(features_dir).resolve())
        if fixtures:
            last["fixtures"] = str(Path(fixtures).resolve())
        if components_dir:
            last["componentsDir"] = str(Path(components_dir).resolve())
        if ui_components_dir:
            last["uiComponentsDir"] = str(Path(ui_components_dir).resolve())
        if fixtures_code_dir:
            last["fixturesCodeDir"] = str(Path(fixtures_code_dir).resolve())
        if helpers_dir:
            last["helpersDir"] = str(Path(helpers_dir).resolve())
        if last:
            meta["lastScan"] = last
    except Exception:
        pass
    reg_path.parent.mkdir(parents=True, exist_ok=True)
    reg_path.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    print(f"✅ Registry written: {reg_path}")
    return str(reg_path)


def main():
    ap = argparse.ArgumentParser(description="Create/Update/Merge reusable component registry from an input folder")
    ap.add_argument("--workflow-dir", required=False, help="Workflow directory (accepted for pipeline consistency)")
    ap.add_argument("--ts", action="store_true", help="Generate TypeScript artifacts (accepted for pipeline consistency)")
    ap.add_argument("--debug", action="store_true", help="Enable debug logging")
    ap.add_argument("--input-dir", required=True, help="Folder to analyze (recursively scans for locator JSONs)")
    ap.add_argument("--registry", required=True, help="Path to registry JSON to create/update")
    ap.add_argument("--mode", choices=["merge", "create"], default="merge", help="Create a new registry or merge into existing")
    ap.add_argument("--no-backup", action="store_true", help="Do not create a timestamped backup of existing registry")
    # Optional extra scan roots
    ap.add_argument("--stepdefs-dir", default="steps", help="Additionally scan this folder for step definitions (.js/.ts)")
    ap.add_argument("--pom-dir", default="pom", help="Additionally scan this folder for POM classes (.js/.ts)")
    ap.add_argument("--utils-dir", default="utils", help="Additionally scan this folder for utility exports (.js/.ts)")
    ap.add_argument("--features-dir", default="features", help="Additionally scan this folder for .feature files to learn phrasing and data keys")
    ap.add_argument("--fixtures", default="testdata", help="Optional test data JSON to ingest keys into conventions.testDataKeys")
    ap.add_argument("--components-dir", required=False, default="components", help="Additionally scan this folder for reusable helper components (.js/.ts)")
    ap.add_argument("--ui-components-dir", default="ui_components", help="Additionally scan this folder for reusable UI components (.js/.ts)")
    ap.add_argument("--fixtures-code-dir", required=False, help="Additionally scan this folder for fixtures/support code (.js/.ts/.json)")
    ap.add_argument("--helpers-dir",  required=False, help="Additionally scan this folder for helper functions (.js/.ts)")

    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    input_dir_p = _resolve_project_path(project, args.input_dir)
    registry_p = _resolve_project_path(project, args.registry)
    features_p = _resolve_project_path(project, args.features_dir)
    fixtures_p = _resolve_project_path(project, args.fixtures)

    stepdefs_p = _resolve_project_path(project, args.stepdefs_dir)
    pom_p = _resolve_project_path(project, args.pom_dir)
    components_p = _resolve_project_path(project, args.components_dir)
    ui_components_p = _resolve_project_path(project, args.ui_components_dir)
    fixtures_code_p = _resolve_project_path(project, args.fixtures_code_dir)

    utils_p = _resolve_project_path(project, args.utils_dir)
    helpers_p = _resolve_project_path(project, args.helpers_dir)

    return generate(
        input_dir_p,
        registry_p,
        mode=args.mode,
        backup=(not args.no_backup),
        stepdefs_dir=stepdefs_p,
        pom_dir=pom_p,
        utils_dir=utils_p,
        features_dir=features_p,
        fixtures=fixtures_p,
        components_dir=components_p,
        ui_components_dir=ui_components_p,
        fixtures_code_dir=fixtures_code_p,
        helpers_dir=helpers_p,
    )


if __name__ == "__main__":
    main()
