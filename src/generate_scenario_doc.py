"""
Generate scenario_doc_<suffix>.md from functional/scenarios/scenario_<suffix>.txt and embeddings.
- Strictly reads scenario from <project>/functional/scenarios (no fallback)
- Queries Lance embeddings via runtime query embedding (no heuristic fallback)
- Optional prompt: prompts/inspect/scenario_doc.prompt (project-level or repo-level)
- Renders via Jinja template if found (templates/inspect/scenario_doc.md.jinja)
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import List

from .retrieval import get_relevant_chunks, extract_keywords  # type: ignore
from .llm_client import LLMClient  # type: ignore
from .raw_log_to_steps_flow import get_steps_flow  # type: ignore

try:
    from jinja2 import Template  # type: ignore
except Exception:
    Template = None  # type: ignore


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def _discover_scenario(project: Path, suffix: str) -> Path:
    p = project / "functional" / "scenarios" / f"scenario_{suffix}.txt"
    if p.exists():
        return p
    raise FileNotFoundError(f"Expected scenario file not found: {p.resolve()}")


def _load_template(project: Path, override_path: str | None) -> str:
    # Search order: explicit override, project-level template, repo-level template
    if override_path:
        op = Path(override_path)
        if op.exists():
            return _read_text(op)
    candidates = [
        project / "templates" / "inspect" / "scenario_doc.md.jinja",
        Path(__file__).resolve().parent.parent / "templates" / "inspect" / "scenario_doc.md.jinja",
    ]
    for c in candidates:
        if c.exists():
            return _read_text(c)
    # default inline template
    return (
        "# Scenario: {{ title }}\n\n"
        "## Intent\n{{ intent }}\n\n"
        "## High-level Steps\n"
        "{% for s in steps %}- {{ s }}\n{% endfor %}\n\n"
        "## Extracted Keywords\n- {{ keywords|join(', ') }}\n\n"
        "## Relevant Excerpts\n{% for snip in snippets %}> {{ snip|replace('\n', '\n> ') }}\n\n{% endfor %}"
    )


def _load_prompt(project: Path, name: str, override_path: str | None) -> str:
    """Search for a prompt file with fallback order similar to templates.
    - explicit override path
    - <project>/prompts/inspect/<name>.prompt
    - <repo_root>/prompts/inspect/<name>.prompt
    Returns empty string if not found.
    """
    if override_path:
        op = Path(override_path)
        if op.exists():
            return _read_text(op)
    candidates = [
        project / "prompts" / "inspect" / f"{name}.prompt",
        Path(__file__).resolve().parent.parent / "prompts" / "inspect" / f"{name}.prompt",
    ]
    for c in candidates:
        if c.exists():
            return _read_text(c)
    return ""



def _humanize_snippet(s: str) -> str:
    """If s is JSON, extract readable text from nested structures; otherwise return as-is.
    
    Handles the nested JSON structure from embeddings which contains:
    - base_path (string) - file path
    - files (array) - file names
    - features (array) - feature tags
    - functional_modules (object) - name and responsibilities
    - business_rules (object) - rule_id and description
    - integrations (object) - system, type, description
    """
    try:
        obj = json.loads(s)
        if isinstance(obj, dict):
            # First try common top-level text fields
            for k in ("chunk_text", "text", "content", "document", "body"):
                v = obj.get(k)
                if isinstance(v, str) and v.strip():
                    return v.strip()
            
            # Extract meaningful content from our embeddings structure
            parts = []
            
            # Extract functional_modules info (most valuable)
            if isinstance(obj.get("functional_modules"), dict):
                fm = obj["functional_modules"]
                if fm.get("name"):
                    parts.append(f"Module: {fm['name']}")
                if fm.get("responsibilities"):
                    parts.append(f"Responsibilities: {fm['responsibilities']}")
            
            # Extract business_rules info
            if isinstance(obj.get("business_rules"), dict):
                br = obj["business_rules"]
                if br.get("rule_id") and br.get("description"):
                    parts.append(f"Rule {br['rule_id']}: {br['description']}")
                elif br.get("description"):
                    parts.append(f"Business Rule: {br['description']}")
            
            # Extract integrations info
            if isinstance(obj.get("integrations"), dict):
                integ = obj["integrations"]
                if integ.get("system") and integ.get("description"):
                    parts.append(f"Integration ({integ['system']}): {integ['description']}")
                elif integ.get("description"):
                    parts.append(f"Integration: {integ['description']}")
            
            # Extract features as tags
            if isinstance(obj.get("features"), list) and obj["features"]:
                features = [str(f) for f in obj["features"] if isinstance(f, str)]
                if features:
                    parts.append(f"Features: {', '.join(features)}")
            
            # Add file context if we have meaningful content
            if parts:
                base_path = obj.get("base_path", "")
                if base_path:
                    # Extract relative path portion (remove drive letter and common prefixes)
                    # Works for any project structure, not application-specific
                    short_path = base_path
                    # Remove drive letter if present (e.g., C:\)
                    if len(short_path) > 2 and short_path[1] == ":":
                        short_path = short_path[2:]
                    # Remove leading slashes
                    short_path = short_path.lstrip("\\/")
                    # Try to find a reasonable relative path by looking for common patterns
                    # like 'src/', 'app/', 'components/', 'engines/', etc.
                    path_markers = ["src", "app", "components", "engines", "services", "controllers", "views", "models", "lib"]
                    for marker in path_markers:
                        marker_with_sep = f"\\{marker}\\" if "\\" in short_path else f"/{marker}/"
                        if marker_with_sep in short_path:
                            idx = short_path.find(marker_with_sep)
                            short_path = short_path[idx + 1:]  # +1 to skip the leading separator
                            break
                    parts.insert(0, f"Source: {short_path}")
                return "\n".join(parts)
            
            # Fallback: recursively extract all string values
            def extract_strings(o, depth=0):
                if depth > 3:  # Prevent infinite recursion
                    return []
                strings = []
                if isinstance(o, dict):
                    for k, v in o.items():
                        if k == "base_path":  # Skip raw paths in fallback
                            continue
                        if isinstance(v, str) and v.strip() and len(v) > 3:
                            strings.append(v.strip())
                        elif isinstance(v, (dict, list)):
                            strings.extend(extract_strings(v, depth + 1))
                elif isinstance(o, list):
                    for item in o:
                        if isinstance(item, str) and item.strip() and len(item) > 3:
                            strings.append(item.strip())
                        elif isinstance(item, (dict, list)):
                            strings.extend(extract_strings(item, depth + 1))
                return strings
            
            all_strings = extract_strings(obj)
            if all_strings:
                return "; ".join(all_strings[:10])  # Limit to prevent huge outputs
            
        elif isinstance(obj, list):
            parts = [str(x) for x in obj if isinstance(x, (str, int, float))]
            if parts:
                return "\n".join(parts)
    except Exception:
        pass
    return s




def _load_analysis_chunks(project: Path, analysis_path: str | None) -> list[str]:
    try:
        p = Path(analysis_path) if analysis_path else project / "functional" / "functional_doc_analysis.json"
        if not p.exists():
            return []
        raw = p.read_text(encoding="utf-8")
        data = json.loads(raw)
        if isinstance(data, dict):
            if isinstance(data.get("chunks"), list):
                return [str(x) for x in data["chunks"] if isinstance(x, (str, int, float))]
            docs = data.get("documents") or data.get("pages") or data.get("sections")
            if isinstance(docs, list):
                out: list[str] = []
                for d in docs:
                    if isinstance(d, dict):
                        t = d.get("text") or d.get("content")
                        if isinstance(t, str) and t.strip():
                            out.append(t.strip())
                    elif isinstance(d, str):
                        out.append(d)
                if out:
                    return out
        return [raw[:20000]]
    except Exception:
        return []


def main():
    ap = argparse.ArgumentParser(description="Generate scenario_doc_<suffix>.md from bindings")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--llm", required=True)
    ap.add_argument("--template", required=False, help="Optional path to a Jinja template")
    ap.add_argument("--prompt", required=False, help="Optional path to a prompt file")
    ap.add_argument("--embeddings-path", required=False, help="Override path to functional_doc_embeddings.lance")
    ap.add_argument("--analysis-path", required=False, help="Path to functional_doc_analysis.json to use as fallback context")
    ap.add_argument("--embed-config", required=False, default="config/embeddings_config.json")
    ap.add_argument("--embed-provider", required=False)
    ap.add_argument("--embed-model", required=False)
    ap.add_argument("--raw-log", required=False, help="Path to raw log JSON (auto-discovered if omitted)")
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    scen_path = _discover_scenario(project, suffix)
    scen_text = _read_text(scen_path).strip()

    title = scen_text.splitlines()[0].strip() if scen_text else suffix
    steps = [ln.strip("- ") for ln in scen_text.splitlines() if ln.strip().startswith("-")]
    if not steps:
        steps = ["Login", "Perform primary action", "Verify outcome", "Logout"]
    intent = next((ln for ln in scen_text.splitlines() if ln and not ln.strip().startswith("-")), title)

    # Primary context: steps flow from raw logs (replaces embeddings)
    steps_flow = get_steps_flow(project, suffix, raw_log_override=getattr(args, "raw_log", None))

    if steps_flow:
        snippets = [steps_flow]
    else:
        # Fallback: embeddings / analysis JSON (legacy path)
        try:
            snippets = get_relevant_chunks(
                project=str(project),
                query_text=scen_text or title,
                top_k=6,
                embeddings_path=args.embeddings_path,
                embed_config=args.embed_config,
                embed_provider=args.embed_provider,
                embed_model=args.embed_model,
            )
        except Exception:
            snippets = []
        if not snippets:
            snippets = _load_analysis_chunks(project, getattr(args, "analysis_path", None))
        snippets = [_humanize_snippet(s) for s in snippets]
    keywords = extract_keywords(scen_text or "", top_k=15)

    # Render
    tpl_text = _load_template(project, args.template)
    prompt_text = _load_prompt(project, "scenario_doc", getattr(args, "prompt", None))

    doc = None
    if getattr(args, "llm", None):
        # LLM path: use prompt + scenario + context to generate full document
        app_flow_link = f"../app_flows/app_flow_{suffix}.md"
        business_rules_link = f"../business_rules/business_rules_{suffix}.md"
        roles_link = f"../roles/roles_{suffix}.md"
        filled = (prompt_text or "").format(
            title=title,
            app_flow_link=app_flow_link,
            business_rules_link=business_rules_link,
            roles_link=roles_link,
        )
        messages = [
            {"role": "system", "content": "You are an expert analyst. Produce a concise, well-structured scenario document in Markdown. Return only the document."},
            {"role": "user", "content": f"{filled}\n\nScenario:\n{scen_text}\n\nRelevant context:\n" + "\n\n".join(snippets)},
        ]
        try:
            client = LLMClient(provider_override=args.llm)
            resp = client.chat(messages=messages)
            got = (resp.get("choices") or [{}])[0].get("message", {}).get("content")
            if isinstance(got, str) and got.strip():
                doc = got.strip()
        except Exception as e:
            print(f"[generate_scenario_doc] LLM call failed: {e}")
            doc = None

    if not doc:
        if Template:
            doc = Template(tpl_text).render(
                title=title,
                intent=intent,
                steps=steps,
                keywords=keywords,
                snippets=snippets,
                prompt=prompt_text,
            )
        else:
            # Very simple fallback
            newline_replacement = '\n> '
            lines = [
                f"# Scenario: {title}",
                "",
                "## Intent",
                intent,
                "",
                "## High-level Steps",
                *[f"- {s}" for s in steps],
                "",
                "## Extracted Keywords",
                f"- {', '.join(keywords)}",
                "",
                "## Relevant Excerpts",
                *[f"> {s.replace(chr(10), newline_replacement)}\n" for s in snippets],
            ]
            doc = "\n".join(lines)

    out_path = project / "functional" / "scenarios" / f"scenario_doc_{suffix}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
    print(f"[OK] Wrote {out_path}")


if __name__ == "__main__":
    main()

