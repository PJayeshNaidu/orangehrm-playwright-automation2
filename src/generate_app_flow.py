"""
Generate app_flow_<suffix>.(txt|md) from scenario_<suffix>.txt and optional bindings.
- txt: Linear chain A -> B -> C
- md: Mermaid graph TD
- Uses Lance-aware retrieval (optional) to improve page inference
- Supports Jinja templates under templates/inspect/app_flow.<ext>.jinja
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import List

from .retrieval import get_relevant_chunks  # type: ignore
from .llm_client import LLMClient  # type: ignore
from .raw_log_to_steps_flow import get_steps_flow  # type: ignore

try:
    from jinja2 import Template  # type: ignore
except Exception:
    Template = None  # type: ignore

# Generic, app-agnostic extraction only. No hardcoded page names.


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def _discover_scenario(project: Path, suffix: str) -> Path:
    p = project / "functional" / "scenarios" / f"scenario_{suffix}.txt"
    if p.exists():
        return p
    raise FileNotFoundError(f"Expected scenario file not found: {p.resolve()}")


def _infer_pages_from_text(text: str) -> List[str]:
    # App-agnostic heuristic extraction of candidate nodes from scenario language
    nodes: List[str] = []
    t = text or ""
    # 1) Quoted phrases often denote UI labels/sections
    for m in re.findall(r"[\"\u201C\u201D]([^\"\u201C\u201D]{2,80})[\"\u201C\u201D]", t):
        nodes.append(m.strip())
    # 2) Phrases after common navigation verbs
    for m in re.findall(r"(?:navigate to|go to|open|select|click)\s+([A-Z][A-Za-z0-9 _:\-/]{2,80})", t, flags=re.I):
        nodes.append(m.strip())
    # 3) Title-like capitalized phrases (first non-bullet line is often the feature)
    first = next((ln.strip() for ln in t.splitlines() if ln.strip() and not ln.strip().startswith("-")), "")
    if first:
        nodes.insert(0, first)
    # Dedup while preserving order and keep it manageable
    seen: set[str] = set()
    ordered: List[str] = []
    for n in nodes:
        k = n.strip()
        if not k or k.lower() in seen:
            continue
        seen.add(k.lower())
        ordered.append(k)
    # Fallback minimal path
    if len(ordered) < 2:
        return [first or "Start", "End"]
    return ordered[:8]


def _load_template(project: Path, fmt: str) -> str | None:
    name = f"app_flow.{fmt}.jinja"
    for base in (
        project / "templates" / "inspect",
        Path(__file__).resolve().parent.parent / "templates" / "inspect",
    ):
        p = base / name
        if p.exists():
            return _read_text(p)
    return None


def _load_prompt(project: Path, name: str, override_path: str | None) -> str:
    if override_path:
        op = Path(override_path)
        if op.exists():
            return _read_text(op)
    for c in (
        project / "prompts" / "inspect" / f"{name}.prompt",
        Path(__file__).resolve().parent.parent / "prompts" / "inspect" / f"{name}.prompt",
    ):
        if c.exists():
            return _read_text(c)
    return ""


def _load_analysis_chunks(project: Path, analysis_path: str | None) -> List[str]:
    try:
        p = Path(analysis_path) if analysis_path else project / "functional" / "functional_doc_analysis.json"
        if not p.exists():
            return []
        raw = p.read_text(encoding="utf-8")
        import json as _json
        data = _json.loads(raw)
        if isinstance(data, dict):
            if isinstance(data.get("chunks"), list):
                return [str(x) for x in data["chunks"] if isinstance(x, (str, int, float))]
            docs = data.get("documents") or data.get("pages") or data.get("sections")
            if isinstance(docs, list):
                out: List[str] = []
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


def _filter_chunks_for_feature(feature_name: str, chunks: List[str]) -> List[str]:
    terms = [w.lower() for w in re.findall(r"[A-Za-z]+", feature_name) if len(w) >= 4]
    if not terms:
        return chunks
    sel = [c for c in chunks if any(t in c.lower() for t in terms)]
    return sel or chunks[:3]




def _render_txt(pages: List[str]) -> str:
    return " -> ".join(pages)


def _render_md(pages: List[str]) -> str:
    lines = ["flowchart TD"]
    if not pages:
        lines.append("  A[Start] --> B[End]")
    else:
        ids = [f"N{i}" for i in range(len(pages))]
        for nid, label in zip(ids, pages):
            safe = label.replace("`", "'")
            lines.append(f"  {nid}[{safe}]")
        for i in range(len(ids) - 1):
            lines.append(f"  {ids[i]} --> {ids[i+1]}")
    body = "\n".join(lines) + "\n"
    return f"```mermaid\n{body}```\n"


def main():
    ap = argparse.ArgumentParser(description="Generate app_flow_<suffix>.(txt|md)")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--format", choices=["txt", "md"], default="md")  # legacy; default mermaid
    ap.add_argument("--flow-type-txt", action="store_true", help="Generate text flow instead of mermaid (default is mermaid)")
    ap.add_argument("--embeddings-path", required=False, help="Override path to functional_doc_embeddings.lance")
    ap.add_argument("--analysis-path", required=False, help="Path to functional_doc_analysis.json to use as fallback context")
    ap.add_argument("--prompt", required=False, help="Optional path to a prompt file")
    ap.add_argument("--llm", required=False, help="LLM provider key from config/llm_config.json (e.g., openrouter, openai, azure)")
    ap.add_argument("--embed-config", required=False, default="config/embeddings_config.json")
    ap.add_argument("--embed-provider", required=False)
    ap.add_argument("--embed-model", required=False)
    ap.add_argument("--raw-log", required=False, help="Path to raw log JSON (auto-discovered if omitted)")
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    scen_path = _discover_scenario(project, suffix)
    scen_text = _read_text(scen_path)

    # Primary context: steps flow from raw logs (replaces embeddings)
    steps_flow = get_steps_flow(project, suffix, raw_log_override=getattr(args, "raw_log", None))

    # Fallback: embeddings / analysis JSON (legacy path)
    if steps_flow:
        filtered_chunks = [steps_flow]
    else:
        try:
            chunks = get_relevant_chunks(
                project=str(project),
                query_text=scen_text or suffix,
                top_k=6,
                embeddings_path=args.embeddings_path,
                embed_config=args.embed_config,
                embed_provider=args.embed_provider,
                embed_model=args.embed_model,
            )
        except Exception:
            chunks = []
        if not chunks:
            chunks = _load_analysis_chunks(project, getattr(args, "analysis_path", None))
        filtered_chunks = _filter_chunks_for_feature(
            next((ln.strip() for ln in scen_text.splitlines() if ln.strip() and not ln.strip().startswith("-")), suffix),
            chunks,
        )

    feature_name = next((ln.strip() for ln in scen_text.splitlines() if ln.strip() and not ln.strip().startswith("-")), suffix)

    # Infer pages strictly from scenario text to avoid cross-feature contamination
    pages = _infer_pages_from_text(scen_text)

    out_dir = project / "functional" / "app_flows"
    out_dir.mkdir(parents=True, exist_ok=True)
    selected_fmt = "txt" if args.flow_type_txt else "md"
    out_path = out_dir / f"app_flow_{suffix}.{selected_fmt}"

    tpl = _load_template(project, args.format)
    prompt_text = _load_prompt(project, "app_flow", getattr(args, "prompt", None))

    content = None
    if getattr(args, "llm", None):
        # Fill placeholders expected by the prompt
        feature_name = next((ln.strip() for ln in scen_text.splitlines() if ln.strip() and not ln.strip().startswith("-")), suffix)
        navigation_data = "\n".join(f"- {p}" for p in pages)
        if steps_flow:
            functional_context = steps_flow.strip()
        else:
            functional_context = ("Scenario:\n" + (scen_text or suffix) + "\n\nRelevant context:\n" + "\n\n".join(filtered_chunks)).strip()
        filled = (prompt_text or "").format(
            feature_name=feature_name,
            navigation_data=navigation_data,
            functional_context=functional_context,
        )
        if args.flow_type_txt:
            filled += "\n\nOverride: Output only a single-line text flow using arrows (->). No additional text."
        else:
            filled += "\n\nOutput: Only a Mermaid flowchart in a single ```mermaid fenced block. No additional text."
        messages = [
            {"role": "system", "content": "You are an expert UX/flows analyst. Return only the flow document."},
            {"role": "user", "content": filled},
        ]
        try:
            client = LLMClient(provider_override=args.llm)
            resp = client.chat(messages=messages)
            out = (resp.get("choices") or [{}])[0].get("message", {}).get("content")
            if isinstance(out, str) and out.strip():
                content = out.strip()
        except Exception as e:
            print(f"[generate_app_flow] LLM call failed: {e}")
            content = None

    if not content:
        if Template and tpl:
            content = Template(tpl).render(pages=pages, prompt=prompt_text)
        else:
            content = _render_txt(pages) if args.flow_type_txt else _render_md(pages)

    # Post-process to avoid Mermaid parse errors
    if content and not args.flow_type_txt:
        try:
            import re as _re
            # Replace {param} path patterns with :param
            content = _re.sub(r"/\{([A-Za-z0-9_]+)\}", r"/:\\1", content)
            # Strip double quotes inside Mermaid node labels to avoid parse errors.
            def _strip_quotes_in_label(m):
                return m.group(0).replace('"', '')
            content = _re.sub(
                r'(?<=[(\[{])[^()\[\]{}]*"[^()\[\]{}]*(?=[)\]}])',
                _strip_quotes_in_label,
                content,
            )
            # Fix URL-path node labels: (/path) or [/path] or [/] — leading slash
            # inside () or [] triggers Mermaid trapezoid/stadium syntax.
            # Convert e.g.  G(/dashboard)  →  G[Dashboard Page]
            #               S[/]          →  S[Home Page]
            def _fix_url_label(m):
                bracket = m.group(1)   # ( or [
                path = m.group(2)      # e.g. /dashboard, /transfer, /
                close = ')' if bracket == '(' else ']'
                path_clean = path.strip('/')
                if not path_clean:
                    name = 'Home Page'
                else:
                    # /transfer → Transfer Page, /account-balance → Account Balance Page
                    name = path_clean.replace('-', ' ').replace('_', ' ').title() + ' Page'
                return f'[{name}]'
            content = _re.sub(
                r'([(\[])(/[A-Za-z0-9_/\-]*)[)\]]',
                _fix_url_label,
                content,
            )
            # Rename `end`/`END`/`End` used as a Mermaid node identifier.
            # `end` is reserved (closes `subgraph` blocks, case-insensitive); using
            # it as a node id makes the parser abort the whole diagram. We rename
            # only when it clearly appears as an identifier — three contexts:
            #   definition  : `END(...)`, `END[...]`, `END{...}`
            #   edge target : `--> END`
            #   edge source : `END --> ...`
            # The display text inside labels like `[End]` is preserved because the
            # preceding `[` blocks the definition lookbehind and there's no `>` for
            # the edge-target pattern.
            content = _re.sub(
                r'(?<![A-Za-z0-9_])(?:END|End|end)(?=[(\[{])',
                'ENDNODE', content,
            )
            content = _re.sub(
                r'(?<=>\s)(?:END|End|end)(?![A-Za-z0-9_])',
                'ENDNODE', content,
            )
            content = _re.sub(
                r'(?<![A-Za-z0-9_])(?:END|End|end)(?=\s+[-=.])',
                'ENDNODE', content,
            )
        except Exception:
            pass

    out_path.write_text(content, encoding="utf-8")
    print(f"[OK] Wrote {out_path}")


if __name__ == "__main__":
    main()

