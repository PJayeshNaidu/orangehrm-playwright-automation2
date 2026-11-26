"""
Generate business_rules_<suffix>.txt from scenario_<suffix>.txt and bindings.
- Uses Lance-aware retrieval (optional) to expand rule hints
- Supports Jinja template at templates/inspect/business_rules.txt.jinja
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import List, Optional

from .retrieval import get_relevant_chunks  # type: ignore
from .llm_client import LLMClient  # type: ignore
from .raw_log_to_steps_flow import get_steps_flow  # type: ignore

try:
    from jinja2 import Template  # type: ignore
except Exception:
    Template = None  # type: ignore

GENERIC_RULE_HINTS = [
    (re.compile(r"authenticat|login|signin|session", re.I), [
        "User must be authenticated to access the feature",
        "Session must remain valid throughout the flow",
    ]),
    (re.compile(r"approv|authoriz|permission|role", re.I), [
        "Only authorized roles can perform restricted actions",
        "Approval or sign-off actions must record actor and timestamp",
    ]),
    (re.compile(r"validate|form|input|field|required", re.I), [
        "Inputs must be validated",
        "Invalid inputs must show actionable error messages",
    ]),
    (re.compile(r"limit|max|threshold|quota|cap", re.I), [
        "Actions must respect configured limits and thresholds",
    ]),
    (re.compile(r"audit|log|trace|record", re.I), [
        "Significant actions must be logged with actor and timestamp",
    ]),
    (re.compile(r"retry|idempotent|timeout|network", re.I), [
        "Actions must be idempotent on retry",
    ]),
]


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def _discover_scenario(project: Path, suffix: str) -> Path:
    p = project / "functional" / "scenarios" / f"scenario_{suffix}.txt"
    if p.exists():
        return p
    raise FileNotFoundError(f"Expected scenario file not found: {p.resolve()}")

# App-agnostic page inference for context only

def _infer_pages(text: str) -> List[str]:
    nodes: List[str] = []
    t = text or ""
    for m in re.findall(r'["“”]([^"“”]{2,80})["“”]', t):
        nodes.append(m.strip())
    for m in re.findall(r'(?:navigate to|go to|open|select|click)\s+([A-Z][A-Za-z0-9 _:\-/]{2,80})', t, flags=re.I):
        nodes.append(m.strip())
    first = next((ln.strip() for ln in t.splitlines() if ln.strip() and not ln.strip().startswith("-")), "")
    if first:
        nodes.insert(0, first)
    seen, out = set(), []
    for n in nodes:
        k = n.strip()
        if not k or k.lower() in seen:
            continue
        seen.add(k.lower())
        out.append(k)
    if len(out) < 2:
        return [first or "Start", "End"]
    return out[:8]


def _extract_assistant_text(resp: dict) -> str:
    try:
        ch = (resp.get("choices") or [{}])[0]
        msg = ch.get("message") or {}
        txt = msg.get("content")
        if isinstance(txt, str):
            return txt
    except Exception:
        pass
    return ""



def _rules_from_text(txt: str) -> List[str]:
    """Infer rules strictly from scenario text to avoid cross-feature leakage."""
    rules: List[str] = []
    hay = txt.lower()
    for rx, bundle in GENERIC_RULE_HINTS:
        if rx.search(hay):
            rules.extend(bundle)
    if not rules:
        rules = [
            "Inputs must be validated",
            "Invalid inputs must show actionable error messages",
            "Actions must be idempotent on retry",
        ]
    # deduplicate preserving order
    seen, out = set(), []
    for r in rules:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return out


def _load_template(project: Path) -> str | None:
    for base in (
        project / "templates" / "inspect",
        Path(__file__).resolve().parent.parent / "templates" / "inspect",
    ):
        p = base / "business_rules.txt.jinja"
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



def main():
    ap = argparse.ArgumentParser(description="Generate business_rules_<suffix>.txt")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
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
    txt = _read_text(scen_path)

    # Primary context: steps flow from raw logs (replaces embeddings)
    steps_flow = get_steps_flow(project, suffix, raw_log_override=getattr(args, "raw_log", None))

    if steps_flow:
        ctx = [steps_flow]
    else:
        # Fallback: embeddings / analysis JSON (legacy path)
        try:
            ctx = get_relevant_chunks(
                project=str(project),
                query_text=txt or suffix,
                top_k=6,
                embeddings_path=args.embeddings_path,
                embed_config=args.embed_config,
                embed_provider=args.embed_provider,
                embed_model=args.embed_model,
            )
        except Exception:
            ctx = []
        if not ctx:
            ctx = _load_analysis_chunks(project, getattr(args, "analysis_path", None))
    rules = _rules_from_text(txt)

    out_dir = project / "functional" / "business_rules"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"business_rules_{suffix}.md"

    tpl = _load_template(project)
    prompt_text = _load_prompt(project, "business_rules", getattr(args, "prompt", None))

    content = None
    feature_name = next((ln.strip() for ln in txt.splitlines() if ln.strip() and not ln.strip().startswith("-")), suffix)
    if getattr(args, "llm", None):
        # Prepare variables for the LLM prompt
        pages = _infer_pages(txt)
        rules_data = "\n".join(f"- {r}" for r in rules)
        pages_data = "\n".join(f"- {p}" for p in pages)
        filled = (prompt_text or "").format(feature_name=feature_name, rules_data=rules_data, pages_data=pages_data)
        messages = [
            {"role": "system", "content": "You are an expert business analyst. Return only the final document in Markdown."},
            {"role": "user", "content": f"{filled}\n\nScenario:\n{txt}\n\nRelevant context:\n" + "\n\n".join(ctx)},
        ]
        try:
            client = LLMClient(provider_override=args.llm)
            resp = client.chat(messages=messages)
            got = _extract_assistant_text(resp).strip()
            if got:
                content = got
        except Exception as e:
            print(f"[generate_business_rules] LLM call failed: {e}")
            content = None

    if not content:
        if Template and tpl:
            content = Template(tpl).render(rules=rules, prompt=prompt_text, feature_name=feature_name)
        else:
            # Simple numbered fallback
            lines = []
            for i, r in enumerate(rules, 1):
                lines.append(f"{i}. {r}")
            content = "\n".join(lines) + "\n"

    out_path.write_text(content, encoding="utf-8")
    print(f"[OK] Wrote {out_path}")


if __name__ == "__main__":
    main()

