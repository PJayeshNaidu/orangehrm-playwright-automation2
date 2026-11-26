"""
End-to-end orchestrator for test artifact generation.

Pipeline:
1) gen_gherkin: enriched TS/TC -> Gherkin feature(s)
2) gen_stepdefs (LLM-only): Features + Registry (+ optional locator) -> step definitions
3) gen_pom: Gherkin + filtered locator -> POM (only pages/controls used in features)
4) gen_pw_spec: Gherkin (+ locator import path) -> Playwright specs (.js by default, .ts with --ts)

Notes:
- Step definitions now require a reusable component registry JSON (deterministic generator removed)
- POMs are restricted to controls referenced in features to keep them lean
- Pass --ts to emit TypeScript POMs and specs
"""
from __future__ import annotations

import argparse, os
from pathlib import Path

from typing import Optional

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

from .gherkin_from_tstc import generate as gen_gherkin_from_tstc
from .steps_from_gherkin import generate as gen_stepdefs_llm
from .pom_generator import generate as gen_pom
from .pw_spec_from_gherkin import generate as gen_pw_spec
from .generate_ui_components import generate as gen_ui_components
from .generate_allpairs import generate as gen_allpairs
from .generate_utils import generate as gen_utils
from .cucumber_config_from_registry import generate as gen_cuke_config
from .reuse_index import build_reuse_index
from .reuse_rewriter import rewrite_stepdefs, rewrite_poms, rewrite_utils


def _relpath(from_dir: Path, to_path: Path) -> str:
    rel = os.path.relpath(to_path.resolve(), from_dir.resolve()).replace("\\", "/")
    if not rel.startswith("."):
        rel = "./" + rel
    return rel


def run_pipeline(
    tstc_path: str,
    locator_json: str,
    out_root: str,
    *,
    llm: str = "openrouter",
    gherkin_prompt: str = "prompts/gherkin_from_tstc_prompt.jinja",
    gherkin_template: str = "templates/gherkin.feature.jinja",
    registry_json: str | None = None,
    ts: bool = False,
    auto_examples: bool = False,
    generate_test_data: bool = False,
    test_data_out: str | None = None,
    test_data_import_path: str | None = None,
    use_registry_pom: bool = False,
    use_registry_steps: str = "materialize",
    use_registry_pom_mode: str = "off",
    ui_components_mode: str = "off",
    ui_components: str | None = None,
    fixtures_mode: str = "off",
    fixtures_input: str | None = None,
    utils_mode: str = "off",
    utils: str | None = None,
    emit_cucumber_config: bool = False,
    reuse_strategy: str = "smart",
) -> None:
    out_root_p = Path(out_root)
    features_dir = out_root_p / "features"
    steps_dir = out_root_p / "steps"
    pom_dir = out_root_p / "pages"
    specs_dir = out_root_p / "specs"
    # Resolve test data paths
    td_out_path = Path(test_data_out) if test_data_out else (out_root_p / "test_data" / "test_data.json")
    td_out_path.parent.mkdir(parents=True, exist_ok=True)

    # Optionally: generate or materialize UI components
    if ui_components_mode and ui_components_mode.lower() != "off":
        try:
            gen_ui_components(
                registry_json,
                str(out_root_p),
                mode=ui_components_mode,
                components=ui_components,
                ts=ts,
            )
        except Exception as e:
            print(f"⚠️ UI components step skipped due to error: {e}")

    # Optionally: generate or materialize utils/helpers
    if utils_mode and utils_mode.lower() != "off":
        try:
            gen_utils(
                registry_json,
                str(out_root_p),
                mode=utils_mode,
                utils=utils,
                ts=ts,
            )
        except Exception as e:
            print(f"⚠️ Utils step skipped due to error: {e}")

    # 1) TS/TC -> Gherkin
    features_dir.mkdir(parents=True, exist_ok=True)
    feature_out = features_dir / (Path(tstc_path).stem + ".feature")
    # Interpret --llm: provider or config path
    llm_arg = llm or "openrouter"
    if os.path.exists(llm_arg) or llm_arg.lower().endswith(".json"):
        llm_config = llm_arg
        llm_provider = None
    else:
        llm_config = "config/llm_config.json"
        llm_provider = llm_arg
    gen_gherkin_from_tstc(
        tstc_path,
        str(feature_out),
        locator_path=locator_json,
        registry_path=registry_json,
        prompt_path=gherkin_prompt,
        template_path=gherkin_template,
        llm_config_path=llm_config,
        llm_provider=llm_provider,
        auto_examples=auto_examples,
        test_data_out=str(td_out_path) if auto_examples else None,
    )

    # Ensure test data file exists (create basic one if not generated by auto_examples)
    if not td_out_path.exists():
        from .test_data_utils import extract_keys_from_tstc, make_fixture_from_keys, write_fixture
        # Extract keys from tstc markdown
        tstc_md = Path(tstc_path).read_text(encoding="utf-8")
        keys = extract_keys_from_tstc(tstc_md)
        if keys:
            fixture = make_fixture_from_keys(keys)
            write_fixture(str(td_out_path), fixture)
            print(f"✅ Created basic test data file: {td_out_path}")

    # 2) Step definitions (LLM-based only). Deterministic generator removed.
    steps_dir.mkdir(parents=True, exist_ok=True)
    if not registry_json:
        raise ValueError("Registry JSON is required for step definition generation. Provide --registry to enable LLM-based stepdefs.")
    # Prefer LLM-based stepdefs using the registry and all features
    llm_arg = llm or "openrouter"
    if os.path.exists(llm_arg) or llm_arg.lower().endswith(".json"):
        llm_config = llm_arg
        llm_provider = None
    else:
        llm_config = "config/llm_config.json"
        llm_provider = llm_arg
    gen_stepdefs_llm(
        str(features_dir),
        registry_json,
        locator_json,
        str(steps_dir),
        prompt_path="prompts/stepdefs_from_gherkin_prompt.jinja",
        llm_config_path=llm_config,
        llm_provider=llm_provider,
        ts=ts,
        test_data_out=str(td_out_path) if generate_test_data else None,
        generate_test_data=generate_test_data,
        use_registry_steps=use_registry_steps,
    )

    # 3) POM from features + filtered locator
    gen_pom(
        str(features_dir),
        locator_json,
        str(out_root_p),
        registry_path=registry_json,
        use_registry_pom_mode=use_registry_pom_mode,
        ts=ts,
        test_data_out=str(td_out_path) if generate_test_data else None,
        generate_test_data=generate_test_data,
    )

    # Smart reuse rewriting: build compact index and rewrite stepdefs/POMs/Utils to call reusable items
    try:
        if (reuse_strategy or "smart").lower() == "smart" and registry_json:
            reuse_index_path = str(out_root_p / "reuse_index.json")
            build_reuse_index(registry_json, locator_json, reuse_index_path)
            report = []
            # Steps
            step_file = steps_dir / ("steps.generated.ts" if ts else "steps.generated.js")
            if step_file.exists():
                n, s_stats = rewrite_stepdefs(str(step_file), reuse_index_path, ts=ts)
                if n:
                    print(f"\u2705 Rewriter applied {n} replacements in {step_file}")
                report.append(f"steps: replacements={s_stats.get('replacements',0)}, unresolved={s_stats.get('unresolved',0)}")
            # POMs -> UI components
            if pom_dir.exists():
                changed, p_stats = rewrite_poms(str(pom_dir), ts=ts)
                if changed:
                    print(f"\u2705 Rewriter updated UI wrapper calls in {changed} POM file(s)")
                report.append(
                    f"poms: files_changed={p_stats.get('files_changed',0)}, sel_click={p_stats.get('sel_click',0)}, sel_fill={p_stats.get('sel_fill',0)}, sel_select={p_stats.get('sel_select',0)}, alias_click={p_stats.get('alias_click',0)}, alias_fill={p_stats.get('alias_fill',0)}, alias_select={p_stats.get('alias_select',0)}"
                )
            # Utils -> prefer POM, else UI components
            udir = out_root_p / "utils"
            if udir.exists():
                uchanged, u_stats = rewrite_utils(str(udir), reuse_index_path, ts=ts)
                if uchanged:
                    print(f"\u2705 Rewriter updated calls in {uchanged} util file(s)")
                report.append(
                    f"utils: files_changed={u_stats.get('files_changed',0)}, pom_pref={u_stats.get('pom_click',0)+u_stats.get('pom_fill',0)+u_stats.get('pom_select',0)}, ui_wrapped={u_stats.get('ui_click',0)+u_stats.get('ui_fill',0)+u_stats.get('ui_select',0)}"
                )
            # Write concise report
            try:
                (out_root_p / "rewrite_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
            except Exception:
                pass
    except Exception as e:
        print(f"\u26a0\ufe0f Smart reuse rewriting skipped due to error: {e}")

    # Optionally: generate pairwise test data via AllPairs
    pairwise_td_path = None
    if fixtures_mode and fixtures_mode.lower() == "allpairs" and fixtures_input:
        try:
            pairwise_td_path = gen_allpairs(fixtures_input, str(out_root_p), ts=ts)
        except Exception as e:
            print(f"\u26a0\ufe0f AllPairs generation skipped due to error: {e}")

    # 4) Playwright specs from features (use locator import path relative to the spec dir)
    specs_dir.mkdir(parents=True, exist_ok=True)
    locator_import_for_specs = _relpath(specs_dir, Path(locator_json))
    # Compute test data import path using precedence: explicit arg > pairwise > generated-out > registry.lastScan.fixtures
    registry_td_path = None
    try:
        if registry_json and Path(registry_json).exists():
            import json as _json
            robj = _json.loads(Path(registry_json).read_text(encoding="utf-8"))
            registry_td_path = (((robj.get("metadata") or {}).get("lastScan") or {}).get("fixtures"))
    except Exception:
        registry_td_path = None

    td_source_for_import = None
    if test_data_import_path:
        td_source_for_import = test_data_import_path
    elif pairwise_td_path:
        td_source_for_import = pairwise_td_path
    elif (auto_examples or generate_test_data):
        td_source_for_import = str(td_out_path)
    elif registry_td_path:
        td_source_for_import = registry_td_path
    # Fallback: If test_data.json exists in out_root, use it
    elif (out_root_p / "test_data" / "test_data.json").exists():
        td_source_for_import = str(out_root_p / "test_data" / "test_data.json")
        print(f"ℹ️  Auto-detected test data file: {td_source_for_import}")

    td_import = _relpath(specs_dir, Path(td_source_for_import)) if td_source_for_import else None

    gen_pw_spec(
        str(features_dir),
        locator_import_for_specs,
        str(specs_dir),
        locator_path=locator_json,
        pom_dir=str(pom_dir),
        registry_path=registry_json,
        use_registry_pom=use_registry_pom,
        ts=ts,
        test_data_import_path=td_import,
        test_data_out=str(td_out_path) if generate_test_data else None,
        generate_test_data=generate_test_data,
    )

    # Write a lightweight Cucumber support loader to attach testData to World (non-invasive)
    try:
        if td_source_for_import:
            support_dir = steps_dir / "support"
            support_dir.mkdir(parents=True, exist_ok=True)
            td_rel_from_support = _relpath(support_dir, Path(td_source_for_import))
            preferred_local = _relpath(support_dir, out_root_p / 'test_data' / 'test_data.json')
            if ts:
                content = (
                    "import { Before } from '@cucumber/cucumber';\n"
                    "// Prefer local out/test_data/test_data.json when present; fall back to computed path.\n"
                    "// Use require for dynamic fallback to keep it simple in Node.\n"
                    "// eslint-disable-next-line @typescript-eslint/no-var-requires\n"
                    "declare const require: any;\n"
                    f"let testData: any;\ntry {{ testData = require('{preferred_local}'); }} catch (e) {{ try {{ testData = require('{td_rel_from_support}'); }} catch (e2) {{ testData = {{}}; }} }}\n"
                    "Before(function() { (this as any).testData = (testData.default ?? testData); });\n"
                )
                (support_dir / "test_data_loader.ts").write_text(content, encoding="utf-8")
            else:
                content = (
                    "const { Before } = require('@cucumber/cucumber');\n"
                    f"let testData; try {{ testData = require('{preferred_local}'); }} catch (e) {{ try {{ testData = require('{td_rel_from_support}'); }} catch (e2) {{ testData = {{}}; }} }}\n"
                    "Before(function() { this.testData = (testData.default ?? testData); });\n"
                )
                (support_dir / "test_data_loader.js").write_text(content, encoding="utf-8")
    except Exception:
        pass

    # Optionally emit cucumber.js configuration based on registry and out structure
    try:
        if emit_cucumber_config:
            gen_cuke_config(
                registry_json,
                str(out_root_p),
                ts=ts,
                include_original=(use_registry_steps == "off"),
            )
    except Exception as e:
        print(f"⚠️ Cucumber config generation skipped due to error: {e}")

    print("\n✅ Orchestration complete:")
    print(f"  Feature: {feature_out}")
    print(f"  Steps:   {steps_dir / ('steps.generated.ts' if ts else 'steps.generated.js')}")
    print(f"  POM:     {pom_dir}")
    print(f"  Specs:   {specs_dir}")
    if auto_examples or generate_test_data:
        print(f"  TestData: {td_out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tstc", required=True, help="Path to enriched TS/TC markdown")
    ap.add_argument("--locator", required=True, help="Path to locator JSON (slim_context.json recommended)")
    ap.add_argument("--out-root", default="out", help="Root output directory (features/, steps/, pages/, specs/)")
    ap.add_argument("--llm", default="openrouter", help="LLM provider name or config JSON path for the Gherkin step and stepdefs")
    ap.add_argument("--gherkin-prompt", default="prompts/gherkin_from_tstc_prompt.jinja")
    ap.add_argument("--gherkin-template", default="templates/gherkin.feature.jinja")
    ap.add_argument("--registry", required=False, help="Optional reusable component registry JSON. If provided, LLM-based stepdefs are generated.")
    ap.add_argument("--ts", action="store_true", help="Emit TypeScript POMs and specs; plumbs through to generators")
    # Test data options
    ap.add_argument("--auto-examples", action="store_true", help="Auto-generate Scenario Outline Examples and fixture from TS/TC data keys")
    ap.add_argument("--generate-test-data", action="store_true", help="Collect placeholders across outputs and write/merge fixture JSON")
    ap.add_argument("--test-data-out", required=False, help="Optional explicit path for the test data JSON (default: <out-root>/test_data/test_data.json)")
    ap.add_argument("--test-data-import-path", required=False, help="Module path used in generated specs to import the JSON (defaults to relative path from specs dir)")
    ap.add_argument("--project", required=False, help="Project root; resolve relative input/artifacts/out paths under this directory")
    ap.add_argument("--use-registry-pom", action="store_true", help="Have spec generator import POMs from a registry-relative location (e.g., <project>/out/pom) if available")
    ap.add_argument("--use-registry-steps-mode", choices=["off","materialize"], default="materialize", help="Reuse mode for step definitions captured in registry libraries")
    ap.add_argument("--use-registry-pom-mode", choices=["off","materialize","import-only","smart"], default="off", help="POM reuse mode for pom_generator: materialize copies full POM code; import-only creates an index that re-exports from original absolute sources; smart = materialize known pages then generate missing ones")
    # UI components
    ap.add_argument("--ui-components-mode", choices=["off","generate","materialize","import-only","smart"], default="off", help="Generate or reuse UI components into <out>/ui_components (smart = import-only for known, generate missing)")
    ap.add_argument("--ui-components", required=False, help="Comma-separated UI component names to generate (default set if omitted)")
    # Fixtures via AllPairs
    ap.add_argument("--fixtures-mode", choices=["off","allpairs"], default="off", help="Generate test_data via AllPairs from --fixtures-input")
    ap.add_argument("--fixtures-input", required=False, help="Path to input values JSON for AllPairs (field -> [values])")
    ap.add_argument("--generate-pairwise", action="store_true", help="Shortcut to enable pairwise test generation (sets --fixtures-mode=allpairs)")
    # Utils
    ap.add_argument("--utils-mode", choices=["off","generate","materialize","import-only","smart"], default="off", help="Generate or reuse utils into <out>/utils (smart = import-only for known, generate missing)")
    ap.add_argument("--utils", required=False, help="Comma-separated util module names to generate (default set if omitted)")
    # Cucumber config
    ap.add_argument("--emit-cucumber-config", action="store_true", help="Emit cucumber.js based on registry and out structure")
    # Reuse strategy
    ap.add_argument("--reuse-strategy", choices=["off","smart"], default="smart", help="Global reuse strategy: smart runs a post-gen rewriter to replace raw Playwright calls with POM/Utils where possible")
    args = ap.parse_args()

    project = getattr(args, "project", None)
    tstc_p = _resolve_project_path(project, args.tstc)
    locator_p = _resolve_project_path(project, args.locator)
    out_root_p = _resolve_project_path(project, args.out_root)
    registry_p = _resolve_project_path(project, args.registry)
    test_data_out_p = _resolve_project_path(project, getattr(args, "test_data_out", None))

    # Derive defaults for per-artifact modes from reuse-strategy if not explicitly set
    ui_mode = getattr(args, "ui_components_mode", "off")
    utils_mode = getattr(args, "utils_mode", "off")
    pom_mode = getattr(args, "use_registry_pom_mode", "off")
    if getattr(args, "reuse_strategy", "smart") == "smart":
        ui_mode = ui_mode if ui_mode != "off" else "smart"
        utils_mode = utils_mode if utils_mode != "off" else "smart"
        pom_mode = pom_mode if pom_mode != "off" else "smart"

    # Handle --generate-pairwise shortcut
    fixtures_mode_val = getattr(args, "fixtures_mode", "off")
    if getattr(args, "generate_pairwise", False):
        fixtures_mode_val = "allpairs"
        print("ℹ️  Pairwise test generation enabled (--generate-pairwise)")

    return run_pipeline(
        tstc_p,
        locator_p,
        out_root_p,
        llm=args.llm,
        gherkin_prompt=args.gherkin_prompt,
        gherkin_template=args.gherkin_template,
        registry_json=registry_p,
        ts=args.ts,
        auto_examples=getattr(args, "auto_examples", False),
        generate_test_data=getattr(args, "generate_test_data", False),
        test_data_out=test_data_out_p,
        test_data_import_path=getattr(args, "test_data_import_path", None),
        use_registry_pom=getattr(args, "use_registry_pom", False),
        use_registry_steps=getattr(args, "use_registry_steps_mode", "materialize"),
        use_registry_pom_mode=pom_mode,
        ui_components_mode=ui_mode,
        ui_components=getattr(args, "ui_components", None),
        fixtures_mode=fixtures_mode_val,
        fixtures_input=_resolve_project_path(project, getattr(args, "fixtures_input", None)),
        utils_mode=utils_mode,
        utils=getattr(args, "utils", None),
        emit_cucumber_config=getattr(args, "emit_cucumber_config", False),
        reuse_strategy=getattr(args, "reuse_strategy", "smart"),
    )


if __name__ == "__main__":
    main()

