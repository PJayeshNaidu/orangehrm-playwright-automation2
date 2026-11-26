"""Local inspect runner

This module is invoked as a subprocess from `e2e_orchestrator.py` when
the user requests the updated/local inspect flow. It mirrors the
local-module-based implementation previously embedded inline in the
orchestrator and will fall back to the original subprocess-based
module invocations if the local modules aren't importable.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import traceback
from pathlib import Path
from typing import Optional, List


def _run(cmd: List[str], cwd: Optional[Path] = None) -> None:
    print(" →", " ".join(cmd))
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def local_inspect(
    project: Path,
    suffix: str,
    llm: Optional[str],
    embeddings_path: Optional[str],
    embed_config: Optional[str],
    embed_provider: Optional[str],
    embed_model: Optional[str],
    analysis_path: Optional[str],
    llm_config: Optional[str],
    inspect_method: str = "original",
) -> None:
    print(f"\n[local_inspect] Project={project} Scenario={suffix} (method={inspect_method})")
    repo_root = Path(__file__).resolve().parent.parent

    # Try local-module imports
    try:
        from src.chatbot_and_artifact.modular_query import CodeFunctionalityAnalyzer
        from src.chatbot_and_artifact.RulesExtractor import RulesExtractor
        from src.chatbot_and_artifact.Roles_simplified import RolesExtractor as RolesSimplifiedExtractor
        from src.chatbot_and_artifact.FlowWithRulesAndRoles import FlowWithRulesAndRoles
        have_local = True
    except Exception as e:
        print("Local inspect modules not importable, falling back to subprocess modules:", e)
        have_local = False

    if not have_local:
        # Build common args and call original scripts as subprocesses
        common = ["--project", str(project), "--scenario-suffix", suffix]
        if embeddings_path:
            common += ["--embeddings-path", embeddings_path]
        if analysis_path:
            common += ["--analysis-path", analysis_path]
        if embed_config:
            common += ["--embed-config", embed_config]
        if embed_provider:
            common += ["--embed-provider", embed_provider]
        if embed_model:
            common += ["--embed-model", embed_model]
        if llm:
            common += ["--llm", llm]
        if llm_config:
            common += ["--llm-config", llm_config]

        # run in sequence (mirrors original behavior)
        if llm:
            _run([sys.executable, "-m", "src.generate_scenario_doc", *common] + (["--llm-config", llm_config] if llm_config else []), repo_root)
            _run([sys.executable, "-m", "src.generate_business_rules", *common] + (["--llm-config", llm_config] if llm_config else []), repo_root)
            _run([sys.executable, "-m", "src.generate_roles", *common] + (["--llm-config", llm_config] if llm_config else []), repo_root)
            _run([sys.executable, "-m", "src.generate_app_flow", *common, "--format", "md"] + (["--llm-config", llm_config] if llm_config else []), repo_root)
        else:
            _run([sys.executable, "-m", "src.generate_scenario_doc", *common], repo_root)
            _run([sys.executable, "-m", "src.generate_business_rules", *common], repo_root)
            _run([sys.executable, "-m", "src.generate_roles", *common], repo_root)
            _run([sys.executable, "-m", "src.generate_app_flow", *common, "--format", "md"], repo_root)
        return

    # Local-module based flow
    feature = suffix
    output_dir = project

    func_dir = output_dir / "functional"
    scen_dir = func_dir / "scenarios"
    br_dir = func_dir / "business_rules"
    roles_dir = func_dir / "roles"
    flow_dir = func_dir / "app_flows"
    scen_dir.mkdir(parents=True, exist_ok=True)
    br_dir.mkdir(parents=True, exist_ok=True)
    roles_dir.mkdir(parents=True, exist_ok=True)
    flow_dir.mkdir(parents=True, exist_ok=True)

    runtime_conf = {}
    try:
        cfg = repo_root / "src" / "chatbot_and_artifact" / "config" / "runtime_config.json"
        if cfg.exists():
            with open(cfg, 'r', encoding='utf-8') as fh:
                runtime_conf = json.load(fh)
    except Exception:
        runtime_conf = {}

    scen_top_k = runtime_conf.get("generate_scenario_doc", {}).get("retrieval_top_k", runtime_conf.get("retrieval", {}).get("default_top_k", 50))
    br_top_k = runtime_conf.get("generate_business_rules", {}).get("retrieval_top_k", runtime_conf.get("retrieval", {}).get("default_top_k", 30))
    roles_top_k = runtime_conf.get("generate_roles", {}).get("retrieval_top_k", runtime_conf.get("retrieval", {}).get("default_top_k", 10))

    # 1) Code functionality analysis
    try:
        print("→ Running CodeFunctionalityAnalyzer (modular_query)...")
        analyzer = CodeFunctionalityAnalyzer(
            lancedb_path=str(func_dir / "lancedb_store"),
            max_prompt_tokens=20000,
            max_retry_attempts=3,
            retry_delay=16,
            api_call_delay=5,
            top_k=scen_top_k,
        )
        res = analyzer.run_with_inspect_prompt(feature)
        func_text = ""
        if isinstance(res, tuple) and len(res) >= 1:
            func_res = res[0]
            if isinstance(func_res, str):
                func_text = func_res
            else:
                try:
                    func_text = json.dumps(func_res, indent=2)
                except Exception:
                    func_text = str(func_res)
        elif isinstance(res, str):
            func_text = res
        else:
            func_text = str(res)
    except Exception as e:
        print("  ✗ CodeFunctionalityAnalyzer failed:", e)
        func_text = f"Error generating functionality analysis: {e}"

    scen_doc_path = scen_dir / f"scenario_doc_{suffix}.md"
    try:
        with open(scen_doc_path, "w", encoding="utf-8") as f:
            f.write(func_text or "")
        print(f"  ✓ Wrote scenario doc: {scen_doc_path}")
    except Exception as e:
        print(f"  ✗ Failed writing scenario doc: {e}")

    # 2) Business rules extraction/search
    try:
        print("→ Running RulesExtractor...")
        repo_rules_prompt = str(repo_root / "prompts" / "inspect" / "business_rules.prompt")
        repo_rules_template = str(repo_root / "src" / "chatbot_and_artifact" / "rules_template.txt")
        rules_ex = RulesExtractor(
            rules_json_path=str(func_dir / "business_rules" / "all_business_rules.json"),
            collection_name="business_rules_embeddings",
            lancedb_path=str(func_dir / "lancedb_store"),
            prompt_path=repo_rules_prompt if (repo_root / "prompts" / "inspect" / "business_rules.prompt").exists() else None,
            template_path=repo_rules_template if (repo_root / "prompts" / "inspect" / "business_rules.template").exists() else None,
            output_dir=str(br_dir),
        )
        try:
            rules_ex.initialize_embeddings(force_refresh=False)
        except Exception:
            pass
        rules_found = []
        try:
            rules_found = rules_ex.search_rules_by_feature(feature, top_k=br_top_k)
            rules_found = rules_ex.format_with_llm(rules_found)
        except Exception as e:
            print("  ⚠ Rules search failed:", e)
            rules_found = []
        br_out_path = br_dir / f"business_rules_{suffix}.md"
        try:
            with open(br_out_path, "w", encoding="utf-8") as f:
                f.write(f"# Business rules for feature: {feature}\n\n")
                f.write(rules_found)
                print(f"  ✓ Wrote business rules: {br_out_path}")
        except Exception as e:
            print("  ✗ Failed writing business rules file:", e)
    except Exception as e:
        print("  ✗ RulesExtractor initialization failed:", e)

    # 3) Roles extraction
    try:
        print("→ Running RolesExtractor (Roles_simplified)...")
        roles_ex = RolesSimplifiedExtractor(
            output_dir=str(roles_dir),
            max_prompt_tokens=20000,
            lance_db_path=str(func_dir / "lancedb_store"),
            all_role_details_path=str(roles_dir / "all_role_details.json"),
            all_role_details_text_path=str(roles_dir / "all_role_details.txt"),
        )
        try:
            roles_result = roles_ex.run(feature, top_k=roles_top_k, api_delay=10, max_retries=5)
        except Exception as e:
            print("  ⚠ RolesExtractor.run failed:", e)
            roles_result = {"chunks": [], "saved_path": None}
        import re as _re
        roles_out_path = roles_dir / f"roles_{suffix}.md"
        roles_json_path = roles_dir / f"roles_{suffix}.json"
        try:
            resp = roles_result.get('final_response') or ""
            codeblock_re = _re.compile(r'```(?:json)?\s*(\{[\s\S]*?\}|\[[\s\S]*?\])\s*```', _re.IGNORECASE)
            m = codeblock_re.search(resp)
            json_saved = False
            if m:
                json_text = m.group(1)
                try:
                    parsed = json.loads(json_text)
                    with open(roles_json_path, 'w', encoding='utf-8') as jf:
                        json.dump(parsed, jf, indent=2, ensure_ascii=False)
                    json_saved = True
                except Exception:
                    try:
                        with open(roles_json_path, 'w', encoding='utf-8') as jf:
                            jf.write(json_text)
                        json_saved = True
                    except Exception:
                        json_saved = False

            md_only = codeblock_re.sub('', resp).strip()
            with open(roles_out_path, "w", encoding="utf-8") as f:
                f.write(f"# Roles related to feature: {feature}\n\n")
                f.write(md_only)

            if json_saved:
                print(f"  ✓ Wrote roles file (markdown): {roles_out_path}")
                print(f"  ✓ Extracted JSON block to: {roles_json_path}")
            else:
                print(f"  ✓ Wrote roles file: {roles_out_path} (no JSON block found)")
        except Exception as e:
            print("  ✗ Failed writing roles file:", e)
    except Exception as e:
        print("  ✗ RolesExtractor failed:", e)

    # 4) Application flow generation
    try:
        print("→ Running FlowWithRulesAndRoles (file-based)...")
        roles_file = str(roles_json_path) if roles_json_path.exists() else str(roles_out_path)
        rules_file = str(br_dir / f"business_rules_{suffix}.md")
        functionality_file = str(scen_doc_path)

        flow_gen = FlowWithRulesAndRoles(
            roles_file_path=roles_file,
            rules_file_path=rules_file,
            functionality_file_path=functionality_file,
            output_dir=str(flow_dir),
            #prompt_file=repo_rules_prompt if (repo_root / "prompts" / "inspect" / "app_flow.prompt").exists() else None,
        )
        flow_res = flow_gen.run(feature, similarity_threshold=0.6)
        flow_raw_path = flow_dir / f"app_flow_{suffix}.md"
        try:
            gf = flow_res["generalized_flow"] if isinstance(flow_res, dict) else None
            gm = flow_res.get("generalized_mermaid") if isinstance(flow_res, dict) else None
            with open(flow_raw_path, "w", encoding="utf-8") as f:
                f.write("```mermaid\n")
                if gf:
                    f.write(gf)
                elif gm:
                    f.write(gm)
                else:
                    f.write(str(flow_res))
                f.write("\n```")
            print(f"  ✓ Wrote app flow: {flow_raw_path}")
        except Exception as e:
            print("  ✗ Failed writing app flow file:", e)
    except Exception as e:
        print("  ✗ FlowWithRulesAndRoles failed:", e)

    print("\n[local_inspect] Completed local-module-based generation.")


def parse_args():
    ap = argparse.ArgumentParser(description="Local inspect runner")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--llm", required=False)
    ap.add_argument("--llm-config", required=False)
    ap.add_argument("--embeddings-path", required=False)
    ap.add_argument("--analysis-path", required=False)
    ap.add_argument("--embed-config", required=False, default="config/embeddings_config.json")
    ap.add_argument("--embed-provider", required=False)
    ap.add_argument("--embed-model", required=False)
    ap.add_argument("--inspect-method", required=False, choices=["original", "updated"], default="updated")
    return ap.parse_args()


def main():
    args = parse_args()
    project = Path(args.project)
    suffix = args.scenario_suffix
    local_inspect(
        project=project,
        suffix=suffix,
        llm=args.llm,
        embeddings_path=args.embeddings_path,
        embed_config=args.embed_config,
        embed_provider=args.embed_provider,
        embed_model=args.embed_model,
        analysis_path=args.analysis_path,
        llm_config=args.llm_config,
        inspect_method=args.inspect_method,
    )


if __name__ == "__main__":
    main()
