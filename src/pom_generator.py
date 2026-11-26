"""
Generate POM classes from a filtered locator, restricted to aliases referenced in Gherkin features.

ENHANCEMENTS (8️⃣):
- Backward compatible support for both "locator" and "selector"
- Pass enriched metadata to templates:
    * display fields -> getter methods
    * popup interactions
    * inline error accessors
    * readonly/mandatory checks
    * reusable component sections (datepicker/table/pagination/etc.)
    * OCR fallback metadata
- No slowdown: deterministic, no MCP/LLM
- Idempotent output

See EnhancedLearnMode+Pipeline.md for target behaviors. :contentReference[oaicite:1]{index=1}
"""
from __future__ import annotations

import argparse, json, re, os, hashlib
from pathlib import Path
from typing import Dict, Set, Optional, Any, Tuple, List
from jinja2 import Template
from .test_data_utils import (
    collect_feature_files,
    extract_placeholders_from_features,
    make_fixture_from_keys,
    write_fixture
)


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


STEP_ALIAS_RE = re.compile(r"\"([A-Za-z0-9_]+)\"\s*$")


def _normalize(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def _norm_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", _normalize(s)).strip("_")[:60]


def _get_semantic_name(alias: str) -> str:
    """Convert txt_Username -> Username, btn_Login -> Login, etc."""
    semantic = alias
    for prefix in ['txt_', 'btn_', 'lnk_', 'ddl_', 'num_', 'chk_', 'rad_', 'rdo_', 'data_']:
        if semantic.startswith(prefix):
            semantic = semantic[len(prefix):]
            break
    return semantic[0].upper() + semantic[1:] if semantic else alias


def _collect_aliases_from_feature(feature_path: Path) -> Set[str]:
    aliases: Set[str] = set()
    text = feature_path.read_text(encoding="utf-8")
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = STEP_ALIAS_RE.search(line)
        if m:
            aliases.add(m.group(1))
    return aliases


def _alias_to_page(locator: Dict) -> Dict[str, str]:
    mapping = {}
    for page_name, pdata in (locator.get("pages") or {}).items():
        for alias in (pdata.get("controls") or pdata.get("locators") or {}).keys():
            mapping[alias] = page_name
    return mapping


def _infer_component_type(ctrl: Dict[str, Any]) -> Optional[str]:
    """
    Low-cost semantic component detection.
    Uses enriched componentId/fieldType/type/dataType.
    """
    cid = str(ctrl.get("componentId") or "")
    if cid:
        base = cid.split("_COMP_")[0].lower()
        return base or None

    t = str(ctrl.get("type") or ctrl.get("dataType") or "").lower()
    ft = str(ctrl.get("fieldType") or "").lower()

    if "date" in t or ft == "date":
        return "date_picker"
    if "table" in t or "grid" in t:
        return "table"
    if "pagination" in t:
        return "pagination"
    if ft == "popup" or "modal" in t:
        return "modal"
    return None


def _make_component_id(label: str, selector: str, ctype: str) -> str:
    base = _norm_key(label or ctype or "component")
    suf = hashlib.sha1((selector or "").encode()).hexdigest()[:6].upper()
    return f"{base}_COMP_{suf}"


def _suggest_method_names(alias: str, ctrl: Dict[str, Any]) -> Dict[str, str]:
    """
    Adds richer method name suggestions for templates:
      - getters for display fields
      - popup actions
      - inline error readers
      - readonly/mandatory checks
    """
    semantic = _get_semantic_name(alias)
    names: Dict[str, str] = {}

    ctype = str(ctrl.get("type") or "").lower()
    field_type = str(ctrl.get("fieldType") or "").lower()
    is_display = bool(ctrl.get("is_display_field"))

    if ctype in ["textbox", "password", "input"] or field_type == "input":
        names["fill"] = names.get("fill") or f"fill_{alias}"
        names["fill_semantic"] = f"fill{semantic}"
        names["get"] = f"get_{alias}"
        names["get_semantic"] = f"get{semantic}"

    if ctype in ["button"] or field_type == "button":
        names["click"] = names.get("click") or f"click_{alias}"
        names["click_semantic"] = f"click{semantic}"

    if ctype in ["link"] or field_type == "link":
        names["click"] = names.get("click") or f"click_{alias}"
        names["click_semantic"] = f"click{semantic}"
        names["get_href"] = f"get_href_{alias}"
        names["get_href_semantic"] = f"getHref{semantic}"

    if ctype in ["hover"] or field_type == "hover":
        names["hover"] = f"hover_{alias}"
        names["hover_semantic"] = f"hover{semantic}"

    if ctype in ["dropdown", "select"] or field_type in ["dropdown", "select"]:
        names["select"] = names.get("select") or f"select_{alias}"
        names["select_semantic"] = f"select{semantic}"
        names["get_selected"] = f"get_selected_{alias}"
        names["get_selected_semantic"] = f"getSelected{semantic}"

    if ctype in ["radio"] or field_type in ["radio"]:
        names["select_radio"] = f"select_radio_{alias}"
        names["select_radio_semantic"] = f"selectRadio{semantic}"
        names["is_checked"] = f"is_checked_{alias}"
        names["is_checked_semantic"] = f"isChecked{semantic}"

    if is_display:
        names["get_display"] = f"get_display_{alias}"
        names["get_display_semantic"] = f"getDisplay{semantic}"

    if ctrl.get("popupMessage") or field_type == "popup":
        names["open_popup"] = f"openPopup{semantic}"
        names["assert_popup"] = f"assertPopup{semantic}"

    if ctrl.get("has_inline_errors"):
        names["get_inline_error"] = f"get_inline_error_{alias}"
        names["get_inline_error_semantic"] = f"getInlineError{semantic}"

    # property checks
    names["is_readonly"] = f"is_readonly_{alias}"
    names["is_readonly_semantic"] = f"isReadonly{semantic}"
    names["is_mandatory"] = f"is_mandatory_{alias}"
    names["is_mandatory_semantic"] = f"isMandatory{semantic}"

    return names


def _enrich_control(alias: str, ctrl: Dict[str, Any], registry: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Normalize schema + attach enriched helper flags for templates.
    Backward compatible: never removes existing keys.
    """
    ctrl2 = dict(ctrl)

    # Normalize selector/locator
    if "locator" not in ctrl2 and "selector" in ctrl2:
        ctrl2["locator"] = ctrl2.get("selector")
    if "selector" not in ctrl2 and "locator" in ctrl2:
        ctrl2["selector"] = ctrl2.get("locator")

    # Flags from enriched pipeline
    field_type = str(ctrl2.get("fieldType") or "").lower()
    ctrl2["is_display_field"] = bool(ctrl2.get("display") is True or field_type == "display")
    ctrl2["is_popup_field"] = bool(field_type == "popup" or ctrl2.get("popupMessage"))
    errs = ctrl2.get("errorMessageCandidates") or []
    ctrl2["has_inline_errors"] = isinstance(errs, list) and len(errs) > 0

    ctrl2["readonly"] = bool(ctrl2.get("readonly", False))
    ctrl2["mandatory"] = bool(ctrl2.get("mandatory", False))
    ctrl2["dataType"] = ctrl2.get("dataType") or ctrl2.get("type") or "text"

    # OCR fallback metadata
    ocr_text = ctrl2.get("ocr_text") or ctrl2.get("ocrText")
    ctrl2["ocr_text"] = ocr_text
    ctrl2["ocr_fallback_enabled"] = bool(ocr_text)

    # Component metadata
    ctype = _infer_component_type(ctrl2)
    ctrl2["componentType"] = ctype
    if not ctrl2.get("componentId") and ctype:
        ctrl2["componentId"] = _make_component_id(
            ctrl2.get("label") or alias,
            ctrl2.get("locator") or ctrl2.get("selector") or "",
            ctype
        )

    # Registry overrides for method names (existing behavior)
    method_names: Dict[str, str] = {}
    # defaults by control type
    ctype_raw = str(ctrl2.get("type") or "").lower()
    if ctype_raw in ["textbox", "password"]:
        method_names["fill"] = f"fill_{alias}"
    elif ctype_raw in ["button"]:
        method_names["click"] = f"click_{alias}"
    elif ctype_raw in ["link"]:
        method_names["click"] = f"click_{alias}"
        method_names["get_href"] = f"get_href_{alias}"
    elif ctype_raw in ["hover"]:
        method_names["hover"] = f"hover_{alias}"
    elif ctype_raw in ["dropdown", "select"]:
        method_names["select"] = f"select_{alias}"

    if registry:
        ui = (registry.get("components", {}).get("ui", {}) or {}).get(alias)
        if ui:
            setter = (((ui.get("playwright") or {}).get("methods") or {}).get("setter"))
            pom_method = (ui.get("pom") or {}).get("method")
            if setter:
                method_names["fill"] = setter
                method_names["select"] = setter
            if pom_method:
                method_names["click"] = pom_method

    # Add richer suggestions
    suggested = _suggest_method_names(alias, ctrl2)
    method_names.update({k: v for k, v in suggested.items() if k not in method_names})

    ctrl2["method_names"] = method_names
    ctrl2["semantic_name"] = _get_semantic_name(alias)

    return ctrl2


def _group_components(controls: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """
    Build component groups for component-based POM sections.
    Output:
      { componentId: { "type": ..., "controls": {alias: ctrl, ...} } }
    """
    comps: Dict[str, Dict[str, Any]] = {}
    for alias, ctrl in controls.items():
        cid = ctrl.get("componentId")
        ctype = ctrl.get("componentType")
        if not cid:
            continue
        bucket = comps.setdefault(str(cid), {"type": ctype, "controls": {}})
        bucket["controls"][alias] = ctrl
    return comps


def generate(
    features_dir: str,
    locator_path: str,
    out_dir: str,
    *,
    pom_template_path: str = "templates/pom.page.js.jinja",
    registry_path: str | None = None,
    use_registry_pom_mode: str = "off",
    ts: bool = False,
    test_data_out: str | None = None,
    generate_test_data: bool = False
) -> None:

    loc = json.loads(Path(locator_path).read_text(encoding="utf-8"))
    alias_page = _alias_to_page(loc)

    # Collect aliases from all .feature files in the provided path (file or directory)
    p = Path(features_dir)
    features: List[Path] = []
    if p.is_file() and p.suffix.lower() == ".feature":
        features = [p]
    else:
        features = list(p.rglob("*.feature"))

    # Optionally generate/merge test data fixture from placeholders in features
    if generate_test_data and test_data_out:
        txt = []
        for f in features:
            try:
                txt.append(f.read_text(encoding="utf-8"))
            except Exception:
                pass
        if txt:
            keys = extract_placeholders_from_features("\n".join(txt))
            if keys:
                fixture = make_fixture_from_keys(keys)
                write_fixture(test_data_out, fixture, prefer_new=False)

    used_aliases: Set[str] = set()
    for f in features:
        used_aliases |= _collect_aliases_from_feature(f)

    pages = loc.get("pages", {})
    out_root = Path(out_dir) / "pages"
    out_root.mkdir(parents=True, exist_ok=True)

    # Choose template based on ts flag (if default js template is used)
    tpl_path = pom_template_path
    if ts and pom_template_path == "templates/pom.page.js.jinja":
        ts_tpl = Path("templates/pom.page.ts.jinja")
        tpl_path = str(ts_tpl) if ts_tpl.exists() else pom_template_path
    tmpl = Template(Path(tpl_path).read_text(encoding="utf-8"))

    # Load registry (optional)
    registry = None
    if registry_path and Path(registry_path).exists():
        try:
            registry = json.loads(Path(registry_path).read_text(encoding="utf-8"))
        except Exception:
            registry = None

    # Registry materialize/import-only/smart modes (UNCHANGED)
    if (use_registry_pom_mode or "off").lower() == "materialize" and isinstance(registry, dict):
        lib_poms = ((registry.get("libraries") or {}).get("poms") or [])
        if lib_poms:
            out_root.mkdir(parents=True, exist_ok=True)
            for ent in lib_poms:
                code = ent.get("code")
                lang = (ent.get("language") or "js").lower()
                src = ent.get("source") or ""
                classes = ent.get("classes") or []
                if not isinstance(code, str) or not code.strip():
                    continue
                base = Path(src).name if src else None
                if not base:
                    ext = ".ts" if (ts or lang == "ts") else ".js"
                    base = (classes[0] + ext) if classes else ("module" + ext)
                (out_root / base).write_text(code, encoding="utf-8")

            # index
            if ts:
                idx_lines = ["// Materialized POM index\n"]
                for ent in lib_poms:
                    src = ent.get("source") or ""
                    classes = ent.get("classes") or []
                    stem = Path(src).stem if src else None
                    if classes:
                        for c in classes:
                            idx_lines.append(f"export {{ {c} }} from './{stem}';\n")
                    elif stem:
                        idx_lines.append(f"export * from './{stem}';\n")
                (out_root / "index.ts").write_text("".join(idx_lines), encoding="utf-8")
            else:
                idx = ["// Materialized POM index\n", "module.exports = {\n"]
                for ent in lib_poms:
                    src = ent.get("source") or ""
                    classes = ent.get("classes") or []
                    stem = Path(src).stem if src else None
                    if classes and stem:
                        for c in classes:
                            idx.append(f"  {c}: require('./{stem}').{c},\n")
                idx.append("};\n")
                (out_root / "index.js").write_text("".join(idx), encoding="utf-8")
            print(f"✅ Materialized POM files to {out_root}")
            return

    pre_exported: list[str] = []
    if (use_registry_pom_mode or "off").lower() == "smart" and isinstance(registry, dict):
        lib_poms = ((registry.get("libraries") or {}).get("poms") or [])
        if lib_poms:
            out_root.mkdir(parents=True, exist_ok=True)
            for ent in lib_poms:
                code = ent.get("code")
                lang = (ent.get("language") or "js").lower()
                src = ent.get("source") or ""
                classes = ent.get("classes") or []
                if not isinstance(code, str) or not code.strip():
                    continue
                base = Path(src).name if src else None
                if not base:
                    ext = ".ts" if (ts or lang == "ts") else ".js"
                    base = (classes[0] + ext) if classes else ("module" + ext)
                dest = out_root / base
                if not dest.exists():
                    dest.write_text(code, encoding="utf-8")
                pre_exported.extend([c for c in classes if isinstance(c, str) and c])

    if (use_registry_pom_mode or "off").lower() == "import-only" and isinstance(registry, dict):
        lib_poms = ((registry.get("libraries") or {}).get("poms") or [])
        if lib_poms:
            out_root.mkdir(parents=True, exist_ok=True)
            if ts:
                idx_lines = ["// Import-only POM index\n"]
                for ent in lib_poms:
                    src = ent.get("source") or ""
                    classes = ent.get("classes") or []
                    if not src:
                        continue
                    pth = Path(src).as_posix()
                    if classes:
                        for c in classes:
                            idx_lines.append(f"export {{ {c} }} from '{pth}';\n")
                    else:
                        idx_lines.append(f"export * from '{pth}';\n")
                (out_root / "index.ts").write_text("".join(idx_lines), encoding="utf-8")
            else:
                idx = ["// Import-only POM index\n", "module.exports = {\n"]
                for ent in lib_poms:
                    src = ent.get("source") or ""
                    classes = ent.get("classes") or []
                    if not src:
                        continue
                    pth = Path(src).as_posix()
                    if classes:
                        for c in classes:
                            idx.append(f"  {c}: require('{pth}').{c},\n")
                idx.append("};\n")
                (out_root / "index.js").write_text("".join(idx), encoding="utf-8")
            print(f"✅ Created import-only POM index in {out_root}")
            return

    exported = []
    for page_name, pdata in pages.items():
        controls = pdata.get("controls") or pdata.get("locators") or {}
        if not isinstance(controls, dict):
            continue

        controls_filtered = {a: c for a, c in controls.items() if a in used_aliases}
        if not controls_filtered:
            continue

        enriched_controls: Dict[str, Dict[str, Any]] = {}
        for alias, ctrl in controls_filtered.items():
            if not isinstance(ctrl, dict):
                continue
            enriched_controls[alias] = _enrich_control(alias, ctrl, registry)

        # Component groups for template sections
        components = _group_components(enriched_controls)

        content = tmpl.render(
            page_name=page_name,
            controls=enriched_controls,
            components=components,
            registry=registry
        )

        ext = ".ts" if ts else ".js"
        (out_root / f"{page_name}{ext}").write_text(content, encoding="utf-8")
        exported.append(page_name)

    # -----------------------------------------------------------------
    # index file (updated to support selector OR locator)
    # -----------------------------------------------------------------
    if ts:
        idx_lines = ["// Auto-generated POM index\n"]
        for fp in sorted(out_root.glob("*.ts")):
            stem = fp.stem
            if stem == 'index':
                continue
            idx_lines.append(f"export * from './{stem}';\n")

        idx_lines.append("\n// Helper function to get control selector from locator JSON\n")

        loc_path = Path(locator_path)
        loc_dir = loc_path.parent
        locator_files = []
        if loc_path.exists():
            locator_files.append(loc_path)
        try:
            for fp in sorted(loc_dir.glob("slim_locator_*.json")):
                if fp.resolve() != loc_path.resolve():
                    locator_files.append(fp)
        except Exception:
            pass
        if not locator_files:
            locator_files.append(loc_path)

        import_names: list[str] = []
        for i, fp in enumerate(locator_files):
            rel = Path(os.path.relpath(fp, out_root)).as_posix()
            var = f"locators_{i}"
            import_names.append(var)
            idx_lines.append(f"import {var} from '{rel}';\n")

        idx_lines.append("\nconst locatorSets = [" + ", ".join(import_names) + "];\n\n")
        idx_lines.append("export function getControlSelector(alias: string): string {\n")
        idx_lines.append("  for (const loc of locatorSets) {\n")
        idx_lines.append("    for (const page of Object.values((loc as any).pages || {})) {\n")
        idx_lines.append("      const c = (page as any).controls?.[alias] || (page as any).locators?.[alias];\n")
        idx_lines.append("      if (c?.locator) return c.locator;\n")
        idx_lines.append("      if (c?.selector) return c.selector;\n")
        idx_lines.append("    }\n")
        idx_lines.append("  }\n")
        idx_lines.append("  throw new Error(`Control selector not found for alias: ${alias}`);\n")
        idx_lines.append("}\n")

        (out_root / "index.ts").write_text("".join(idx_lines), encoding="utf-8")

    else:
        idx = ["// Auto-generated POM index\n", "module.exports = {\n"]
        for fp in sorted(out_root.glob("*.js")):
            stem = fp.stem
            idx.append(f"  ...require('./{stem}'),\n")
        idx.append("};\n")

        loc_path = Path(locator_path)
        loc_dir = loc_path.parent
        locator_files = []
        if loc_path.exists():
            locator_files.append(loc_path)
        try:
            for fp in sorted(loc_dir.glob("slim_locator_*.json")):
                if fp.resolve() != loc_path.resolve():
                    locator_files.append(fp)
        except Exception:
            pass
        if not locator_files:
            locator_files.append(loc_path)

        idx.append("\nconst locatorSets = [\n")
        for fp in locator_files:
            rel = Path(os.path.relpath(fp, out_root)).as_posix()
            idx.append(f"  require('{rel}'),\n")
        idx.append("];\n\n")
        idx.append("function getControlSelector(alias) {\n")
        idx.append("  for (const loc of locatorSets) {\n")
        idx.append("    for (const page of Object.values(loc.pages || {})) {\n")
        idx.append("      const c = (page.controls && page.controls[alias]) || (page.locators && page.locators[alias]);\n")
        idx.append("      if (c && c.locator) return c.locator;\n")
        idx.append("      if (c && c.selector) return c.selector;\n")
        idx.append("    }\n")
        idx.append("  }\n")
        idx.append("  throw new Error(`Control selector not found for alias: ${alias}`);\n")
        idx.append("}\n\n")
        idx.append("module.exports.getControlSelector = getControlSelector;\n")

        (out_root / "index.js").write_text("".join(idx), encoding="utf-8")

    print(f"✅ Wrote POM files to {out_root}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--features", required=True, help="Path to a feature file or a directory containing .feature files")
    ap.add_argument("--locator", required=True, help="Path to filtered locator JSON (slim_context.json / navigation_locator.json)")
    ap.add_argument("--out-dir", required=True, help="Directory to write Page objects under out-dir/pages")
    ap.add_argument("--template", default="templates/pom.page.js.jinja")
    ap.add_argument("--registry", required=False, help="Optional reusable component registry JSON to influence method names and enable reuse from libraries")
    ap.add_argument("--use-registry-pom-mode", choices=["off","materialize","import-only","smart"], default="off",
                    help="Reuse mode for POMs captured in registry libraries: materialize copies full POM code; "
                         "import-only creates an index that re-exports from original absolute sources; "
                         "smart = materialize known pages then generate missing ones")
    ap.add_argument("--ts", action="store_true",
                    help="Emit TypeScript (.ts) POM files and index.ts; swap to templates/pom.page.ts.jinja by default")
    ap.add_argument("--test-data-out", required=False,
                    help="Optional output path to write/merge fixture JSON discovered from placeholders in features")
    ap.add_argument("--generate-test-data", action="store_true",
                    help="Collect <placeholders> in features and write a merged fixture JSON")
    ap.add_argument("--project", required=False,
                    help="Project root; resolve relative input/artifacts/out paths under this directory")
    args = ap.parse_args()

    template = args.template
    if args.ts and args.template == "templates/pom.page.js.jinja":
        template = "templates/pom.page.ts.jinja"

    project = getattr(args, "project", None)
    features_p = _resolve_project_path(project, args.features)
    locator_p = _resolve_project_path(project, args.locator)
    out_dir_p = _resolve_project_path(project, args.out_dir)
    registry_p = _resolve_project_path(project, args.registry)
    test_data_out_p = _resolve_project_path(project, getattr(args, "test_data_out", None))

    return generate(
        features_p,
        locator_p,
        out_dir_p,
        pom_template_path=template,
        registry_path=registry_p,
        use_registry_pom_mode=getattr(args, "use_registry_pom_mode", "off"),
        ts=args.ts,
        test_data_out=test_data_out_p,
        generate_test_data=getattr(args, "generate_test_data", False),
    )


if __name__ == "__main__":
    main()
