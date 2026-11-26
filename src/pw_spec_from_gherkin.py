"""
Enhanced Playwright Spec Generator (Deterministic Binding Upgrade)
- Replaces "<key>" placeholders with testData[key] (valueExpr).
- Builds aliasToPage from locator JSON.
- Builds aliasToMethods via action+alias rules (with registry overrides).
- Never emits empty alias strings; falls back to page-level visibility for expectVisible.
- expectVisible uses message aliases (popup/error/message) when present.
- No hardcoded literal UI values in specs.
- Backward compatible & idempotent.
"""

from __future__ import annotations
import argparse, json, os, re, sys
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from jinja2 import Template
from .test_data_utils import (
    extract_placeholders_from_features,
    make_fixture_from_keys,
    write_fixture,
    normalize_key_name
)

# ──────────────────────────────────────────────────────────────────────────────
# Step regexes (supports empty fill)
# ──────────────────────────────────────────────────────────────────────────────
STEP_FILL_RE = re.compile(
    r'I\s+(?:enter|type|fill)\s+"(.+?)"\s+(?:into)\s+"([A-Za-z0-9_:]+)"',
    re.IGNORECASE
)
STEP_EMPTYFILL_RE = re.compile(
    r'I\s+(?:enter|type|fill)\s+into\s+"([A-Za-z0-9_:]+)"',
    re.IGNORECASE
)
STEP_SELECT_RE = re.compile(
    r'I\s+(?:select|selectOption)\s+"(.+?)"\s+(?:in)\s+"([A-Za-z0-9_:]+)"',
    re.IGNORECASE
)
STEP_CLICK_RE = re.compile(
    r'I\s+click\s+(?:on\s+)?"([A-Za-z0-9_]+)"',
    re.IGNORECASE
)
STEP_SEE_RE = re.compile(
    r'I\s+(?:should\s+see|expectVisible)\s+(?:on\s+)?"([A-Za-z0-9_]+)"',
    re.IGNORECASE
)
STEP_SELECT_RADIO_RE = re.compile(
    r'I\s+select\s+radio\s+"([A-Za-z0-9_]+)"',
    re.IGNORECASE
)

# THEN patterns already supported in pipeline
THEN_READONLY_RE = re.compile(r'Then the "([^"]+)" field should be readonly', re.IGNORECASE)
THEN_MANDATORY_RE = re.compile(r'Then the "([^"]+)" field should be mandatory', re.IGNORECASE)
THEN_VISIBLE_RE = re.compile(r'Then the "([^"]+)" should be visible', re.IGNORECASE)
THEN_HIDDEN_RE = re.compile(r'Then the "([^"]+)" should be hidden', re.IGNORECASE)
THEN_INLINE_ERR_RE = re.compile(r'Then inline validation error should be shown for "([^"]+)"', re.IGNORECASE)
THEN_DISPLAY_RE = re.compile(r'Then the "([^"]+)" value should be displayed', re.IRONORECASE) if False else re.compile(r'Then the "([^"]+)" value should be displayed', re.IGNORECASE)
THEN_POPUP_RE = re.compile(r'Then popup message "([^"]+)" should be displayed', re.IGNORECASE)
THEN_PAGE_MSG_RE = re.compile(r'Then page message "([^"]+)" should be shown', re.IGNORECASE)


# ──────────────────────────────────────────────────────────────────────────────
# Path helpers
# ──────────────────────────────────────────────────────────────────────────────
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


# ──────────────────────────────────────────────────────────────────────────────
# Normalizers
# ──────────────────────────────────────────────────────────────────────────────
def _normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def _norm_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", _normalize(s)).strip("_")

def _tokens_to_page_class(page_key: str) -> str:
    if not page_key:
        return "UnknownPage"
    toks = re.split(r"[_\-\s]+", str(page_key).strip())
    toks = [t for t in toks if t]
    name = "".join(t[:1].upper() + t[1:] for t in toks) if toks else "Unknown"
    return f"{name}Page"


# ──────────────────────────────────────────────────────────────────────────────
# Locator helpers
# ──────────────────────────────────────────────────────────────────────────────
def _selector_from_control(ctrl: Dict[str, Any]) -> Optional[str]:
    if not ctrl:
        return None
    return ctrl.get("locator") or ctrl.get("selector")

def _iter_pages_controls(locator_json: Dict[str, Any]):
    pages = locator_json.get("pages") or {}
    for page_key, pdata in pages.items():
        controls = pdata.get("controls") or pdata.get("locators") or {}
        if not isinstance(controls, dict):
            continue
        yield page_key, controls

def _build_alias_to_page(locator_json: Dict[str, Any]) -> Dict[str, str]:
    alias_to_page: Dict[str, str] = {}
    if not locator_json:
        return alias_to_page
    for page_key, controls in _iter_pages_controls(locator_json):
        page_cls = _tokens_to_page_class(page_key)
        for alias in controls.keys():
            if alias and isinstance(alias, str):
                alias_to_page[alias] = page_cls
    return alias_to_page

def _category_from_control(ctrl: Optional[Dict[str, Any]]) -> str:
    if not ctrl:
        return "unknown"
    field_type = str(ctrl.get("fieldType") or "").lower()
    ctype = str(ctrl.get("type") or ctrl.get("dataType") or "").lower()

    if field_type in ("input", "text", "number", "currency", "date", "datetime", "textarea"):
        return "input"
    if field_type in ("dropdown", "select"):
        return "select"
    if field_type in ("radio",):
        return "radio"
    if field_type in ("checkbox",):
        return "checkbox"
    if field_type in ("button", "link", "dropdownoption", "menuitem"):
        return "button"
    if field_type in ("display",):
        return "display"
    if field_type in ("popup", "modal"):
        return "popup"
    if field_type in ("error", "message"):
        return "message"

    if ctype in ("textbox", "password", "input", "number", "currency", "date", "datetime", "textarea"):
        return "input"
    if ctype in ("dropdown", "select"):
        return "select"
    if ctype in ("radio",):
        return "radio"
    if ctype in ("checkbox",):
        return "checkbox"
    if ctype in ("button", "link", "dropdownoption", "menuitem"):
        return "button"
    if "toast" in ctype or "banner" in ctype or "alert" in ctype or "modal" in ctype:
        return "message"

    return "unknown"

def _find_alias_by_label(locator_json: Dict[str, Any], label: str) -> Optional[str]:
    if not locator_json or not label:
        return None
    key = _norm_key(label)
    for _, controls in _iter_pages_controls(locator_json):
        for alias, ctrl in controls.items():
            lab = ctrl.get("label") or alias
            if _norm_key(str(lab)) == key:
                return alias
    return None

def _find_control(locator_json: Dict[str, Any], alias: str) -> Optional[Dict[str, Any]]:
    if not locator_json or not alias:
        return None
    for _, controls in _iter_pages_controls(locator_json):
        c = controls.get(alias)
        if isinstance(c, dict):
            return c
    return None


# ──────────────────────────────────────────────────────────────────────────────
# Registry
# ──────────────────────────────────────────────────────────────────────────────
def _load_registry(registry_path: Optional[str]) -> Optional[Dict[str, Any]]:
    if not registry_path:
        return None
    rp = Path(registry_path)
    if not rp.exists():
        return None
    try:
        return json.loads(rp.read_text(encoding="utf-8"))
    except Exception:
        return None

def _registry_method_override(registry: Optional[Dict[str, Any]], alias: str, action: str) -> Optional[str]:
    if not registry or not alias:
        return None
    ui = ((registry.get("components") or {}).get("ui") or {}).get(alias)
    if not isinstance(ui, dict):
        return None
    pom_method = (ui.get("pom") or {}).get("method")
    pw_methods = (ui.get("playwright") or {}).get("methods") or {}
    setter = pw_methods.get("setter")
    clicker = pw_methods.get("clicker") or pw_methods.get("click")

    a = (action or "").lower()
    if a in ("fill", "enter", "type"):
        return setter or pom_method
    if a in ("selectoption", "select"):
        return setter or pom_method
    if a == "select_radio":
        return setter or pom_method
    if a == "click":
        return clicker or pom_method
    if a == "expectvisible":
        return pom_method
    return pom_method


# ──────────────────────────────────────────────────────────────────────────────
# Parsing & decoration
# ──────────────────────────────────────────────────────────────────────────────
def _parse_steps(gtxt: str) -> List[Dict[str, Any]]:
    steps: List[Dict[str, Any]] = []
    for line in gtxt.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue

        m = STEP_FILL_RE.search(s)
        if m:
            steps.append({"action": "fill", "alias": m.group(2), "value": m.group(1), "raw": s})
            continue

        m = STEP_EMPTYFILL_RE.search(s)
        if m:
            steps.append({"action": "fill", "alias": m.group(1), "value": "", "raw": s})
            continue

        m = STEP_SELECT_RE.search(s)
        if m:
            steps.append({"action": "selectOption", "alias": m.group(2), "value": m.group(1), "raw": s})
            continue

        m = STEP_CLICK_RE.search(s)
        if m:
            steps.append({"action": "click", "alias": m.group(1), "raw": s})
            continue

        m = STEP_SEE_RE.search(s)
        if m:
            steps.append({"action": "expectVisible", "alias": m.group(1), "raw": s})
            continue

        m = STEP_SELECT_RADIO_RE.search(s)
        if m:
            steps.append({"action": "select_radio", "alias": m.group(1), "raw": s})
            continue

    return steps

def _decorate_testdata_expr(steps: List[Dict[str, Any]]) -> None:
    """
    For any step having 'value':
      - If the value is `<key>`, create step['valueExpr'] = testData[key]
      - Else leave literal out of the template path: we still expose as valueExpr but template must prefer valueExpr.
    """
    for st in steps:
        val = st.get("value")
        if val is None:
            continue
        v = str(val).strip()
        m = re.fullmatch(r"<\s*([A-Za-z_][A-Za-z0-9_]*)\s*>", v)
        if m:
            key = m.group(1)
            st["valueKey"] = key
            st["valueIsPlaceholder"] = True
            st["valueExpr"] = f"testData[{repr(key)}]"
        else:
            # Use as literal expression but still route through template variable to avoid hardcoding directly in spec text
            st["valueIsPlaceholder"] = False
            # Wrap in JS string literal safely
            lit = v.replace("\\", "\\\\").replace("`", "\\`")
            st["valueExpr"] = f"`{lit}`"

def _extract_enriched_assertions(gtxt: str) -> List[Dict[str, Any]]:
    asserts = []
    for line in gtxt.splitlines():
        s = line.strip()
        if not s:
            continue

        m = THEN_READONLY_RE.search(s)
        if m:
            asserts.append({"type": "readonly", "field": m.group(1)})
            continue
        m = THEN_MANDATORY_RE.search(s)
        if m:
            asserts.append({"type": "mandatory", "field": m.group(1)})
            continue
        m = THEN_VISIBLE_RE.search(s)
        if m:
            asserts.append({"type": "visible", "field": m.group(1)})
            continue
        m = THEN_HIDDEN_RE.search(s)
        if m:
            asserts.append({"type": "hidden", "field": m.group(1)})
            continue
        m = THEN_INLINE_ERR_RE.search(s)
        if m:
            asserts.append({"type": "inline_error", "field": m.group(1)})
            continue
        m = THEN_DISPLAY_RE.search(s)
        if m:
            asserts.append({"type": "display_value", "field": m.group(1)})
            continue
        m = THEN_POPUP_RE.search(s)
        if m:
            asserts.append({"type": "popup", "message": m.group(1)})
            continue
        m = THEN_PAGE_MSG_RE.search(s)
        if m:
            asserts.append({"type": "page_message", "message": m.group(1)})
            continue

    return asserts


# ──────────────────────────────────────────────────────────────────────────────
# Deterministic binding & fallbacks
# ──────────────────────────────────────────────────────────────────────────────
def _build_alias_to_methods(
    steps: List[Dict[str, Any]],
    locator_json: Dict[str, Any],
    registry: Optional[Dict[str, Any]]
) -> Dict[Tuple[str, str], str]:
    alias_to_methods: Dict[Tuple[str, str], str] = {}
    for st in steps:
        alias = st.get("alias") or ""
        action = st.get("action") or ""
        if not alias or not action:
            continue
        ctrl = _find_control(locator_json, alias)
        category = _category_from_control(ctrl)
        override = _registry_method_override(registry, alias, action)
        method = override or _default_method_for(alias, action, category)
        alias_to_methods[(alias, action)] = method
    return alias_to_methods

def _default_method_for(alias: str, action: str, category: str) -> str:
    a = (action or "").lower()
    if category == "input":
        return f"fill_{alias}"
    if category in ("button", "checkbox"):
        return f"click_{alias}"
    if category == "radio":
        return f"select_radio_{alias}"
    if category == "select":
        return f"select_{alias}"
    return f"{a}_{alias}" if a else alias

def _repair_and_annotate_steps(
    steps: List[Dict[str, Any]],
    locator_json: Dict[str, Any],
    alias_to_page: Dict[str, str]
) -> List[Dict[str, Any]]:
    repaired: List[Dict[str, Any]] = []
    current_page_cls: Optional[str] = None

    for st in steps:
        alias = (st.get("alias") or "").strip()
        action = st.get("action") or ""
        raw = st.get("raw") or ""
        resolved_alias = alias

        if resolved_alias and locator_json:
            if resolved_alias not in alias_to_page:
                alt = _find_alias_by_label(locator_json, resolved_alias)
                if alt:
                    resolved_alias = alt

        if not resolved_alias and locator_json:
            quoted = re.findall(r'"([^"]+)"', raw)
            for q in quoted:
                alt = _find_alias_by_label(locator_json, q)
                if alt:
                    resolved_alias = alt
                    break

        if resolved_alias:
            st["alias"] = resolved_alias
            ctrl = _find_control(locator_json, resolved_alias)
            st["control"] = ctrl or {}
            st["pageClass"] = alias_to_page.get(resolved_alias)
            if st["pageClass"]:
                current_page_cls = st["pageClass"]

            # Message alias awareness for expectVisible:
            if action.lower() == "expectvisible":
                ft = (st["control"].get("fieldType") or "").lower()
                st["isMessageAlias"] = ft in ("message", "popup", "error") or resolved_alias.startswith(("msg_", "popup_", "err_"))
                st["messageFieldType"] = ft if st.get("isMessageAlias") else None

            st["unresolved"] = False
            repaired.append(st)
            continue

        # Unresolved
        st["unresolved"] = True
        st["pageClass"] = current_page_cls

        if action == "expectVisible":
            if current_page_cls:
                st["fallback_to_page_visible"] = True
                st["isMessageAlias"] = False
                repaired.append(st)
                print(
                    f"[WARN] expectVisible had no resolvable alias. Falling back to page visibility: {current_page_cls}. Raw: {raw}",
                    file=sys.stderr
                )
            else:
                # Keep unresolved expectVisible for TODO generation
                st["unresolved"] = True
                st["unresolved_reason"] = "No alias and no current page"
                st["unresolved_source"] = {
                    "pipeline_step": "pw_spec_from_gherkin",
                    "detection_type": "alias_resolution",
                    "description": "expectVisible step could not resolve alias and no current page context"
                }
                repaired.append(st)
                print(
                    f"[WARN] Keeping unresolved expectVisible step for TODO generation. Raw: {raw}",
                    file=sys.stderr
                )
            continue

        # Keep unresolved steps for TODO generation instead of dropping them
        st["unresolved"] = True
        st["unresolved_reason"] = f"No resolvable alias for action={action}"
        st["unresolved_source"] = {
            "pipeline_step": "pw_spec_from_gherkin",
            "detection_type": "alias_resolution",
            "description": f"Could not resolve alias for action '{action}' during Playwright spec generation"
        }
        repaired.append(st)
        print(
            f"[WARN] Keeping unresolved step for TODO generation. Action={action}. Raw: {raw}",
            file=sys.stderr
        )

    return repaired


# ──────────────────────────────────────────────────────────────────────────────
# Generation
# ──────────────────────────────────────────────────────────────────────────────
def generate(
    features_path: str,
    locator_import_path: str,
    out_dir: str,
    *,
    template_path: str = "templates/playwright.spec.jinja",
    locator_path: Optional[str] = None,
    pom_dir: Optional[str] = None,
    registry_path: Optional[str] = None,
    use_registry_pom: bool = False,
    ts: bool = False,
    test_data_import_path: Optional[str] = None,
    test_data_out: Optional[str] = None,
    generate_test_data: bool = False,
):
    # Load locator (enriched)
    locator_json: Dict[str, Any] = {}
    if locator_path and Path(locator_path).exists():
        try:
            locator_json = json.loads(Path(locator_path).read_text(encoding="utf-8"))
        except Exception:
            locator_json = {}

    registry = _load_registry(registry_path) if (use_registry_pom and registry_path) else None
    alias_to_page = _build_alias_to_page(locator_json)

    p = Path(features_path)
    feature_files = [p] if p.is_file() else list(p.rglob("*.feature"))

    out_root = Path(out_dir)
    out_root.mkdir(parents=True, exist_ok=True)

    tpl_path = template_path
    if ts and template_path == "templates/playwright.spec.jinja":
        ts_tpl = Path("templates/playwright.spec.ts.jinja")
        tpl_path = str(ts_tpl) if ts_tpl.exists() else template_path

    tmpl = Template(Path(tpl_path).read_text(encoding="utf-8"))

    for f in feature_files:
        gtxt = f.read_text(encoding="utf-8")

        # Parse & decorate steps
        steps = _parse_steps(gtxt)

        # Ensures "<key>" → testData['key'] when applicable, and may set st['valueExpr']
        _decorate_testdata_expr(steps)

        # Guarantee a usable dataExpr on every step that might need a value.
        # If valueExpr is missing, derive from data_key or literal value (including empty-fill).
        for st in steps:
            if "valueExpr" in st and st["valueExpr"] is not None:
                st["dataExpr"] = st["valueExpr"]
            else:
                if st.get("data_key"):                         # e.g., came from <key>
                    st["dataExpr"] = f"testData['{st['data_key']}']"
                elif "value" in st:                            # literal provided (can be empty string)
                    # wrap safely as a JS string literal
                    v = st.get("value", "")
                    # if you already have a helper to quote safely, use it; else simple replace is ok for now
                    v = v.replace("\\", "\\\\").replace("'", "\\'")
                    st["dataExpr"] = f"'{v}'"
                else:
                    # not a value-carrying step (click/expect), leave unset
                    pass

        # Now proceed with alias/page repair & enrichment
        steps = _repair_and_annotate_steps(steps, locator_json, alias_to_page)
        alias_to_methods = _build_alias_to_methods(steps, locator_json, registry)

        # Assertions extraction unchanged
        assertions = _extract_enriched_assertions(gtxt)
        for a in assertions:
            if "field" in a:
                alias = _find_alias_by_label(locator_json, a["field"]) if locator_json else None
                ctrl = _find_control(locator_json, alias) if alias else None
                a["alias"] = alias
                a["selector"] = _selector_from_control(ctrl)
                a["control"] = ctrl or {}
                a["pageClass"] = alias_to_page.get(alias) if alias else None

        data = {
            "imports": [],
            "steps": steps,
            "assertions": assertions,
            "locator_import_path": locator_import_path,
            "scenario_name": f.stem,
            "use_pom": False,
            # Deterministic maps for templates
            "aliasToPage": alias_to_page,
            "aliasToMethods": {f"{k[0]}::{k[1]}": v for k, v in alias_to_methods.items()},
        }

        if test_data_import_path:
            data["test_data_import_path"] = test_data_import_path

        has_pom_index = False
        if pom_dir:
            if ts and (Path(pom_dir) / "index.ts").exists():
                has_pom_index = True
            elif (Path(pom_dir) / "index.js").exists():
                has_pom_index = True

        if has_pom_index:
            data["use_pom"] = True
            rel = os.path.relpath(Path(pom_dir).resolve(), out_root.resolve()).replace("\\", "/")
            if not rel.startswith("."):
                rel = "./" + rel
            data["pom_import_path"] = rel + ("/index" if ts else "")

        if generate_test_data and test_data_out:
            keys = extract_placeholders_from_features(gtxt)
            if keys:
                fixture = make_fixture_from_keys(keys)
                write_fixture(test_data_out, fixture, prefer_new=False)

        spec_name = f.stem + (".spec.ts" if ts else ".spec.js")
        spec_path = out_root / spec_name
        spec_text = tmpl.render(**data)
        spec_path.write_text(spec_text, encoding="utf-8")
        print(f"✅ Wrote {spec_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--features", required=True)
    ap.add_argument("--locator-import-path", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--template", default="templates/playwright.spec.jinja")
    ap.add_argument("--locator", required=False)
    ap.add_argument("--pom-dir", required=False)
    ap.add_argument("--registry", required=False)
    ap.add_argument("--use-registry-pom", action="store_true")
    ap.add_argument("--ts", action="store_true")
    ap.add_argument("--test-data-import-path", required=False)
    ap.add_argument("--test-data-out", required=False)
    ap.add_argument("--generate-test-data", action="store_true")
    ap.add_argument("--project", required=False)
    args = ap.parse_args()

    project = args.project
    features_p = _resolve_project_path(project, args.features)
    out_p = _resolve_project_path(project, args.out_dir)
    locator_p = _resolve_project_path(project, args.locator)
    pom_p = _resolve_project_path(project, args.pom_dir)
    registry_p = _resolve_project_path(project, args.registry)
    test_data_out_p = _resolve_project_path(project, args.test_data_out)

    return generate(
        features_p,
        args.locator_import_path,
        out_p,
        template_path=args.template,
        locator_path=locator_p,
        pom_dir=pom_p,
        registry_path=registry_p,
        use_registry_pom=args.use_registry_pom,
        ts=args.ts,
        test_data_import_path=args.test_data_import_path,
        test_data_out=test_data_out_p,
        generate_test_data=args.generate_test_data,
    )


if __name__ == "__main__":
    main()
