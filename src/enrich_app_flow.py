from __future__ import annotations

"""
Enrich an authored app flow using navigation_locator.json transitions.

Inputs:
  --project <dir>
  --scenario-suffix <suffix>
  --locator <project>/locators/navigation_locator.json
  --in <project>/functional/app_flows/app_flow_<suffix>.md
  --out <project>/functional/app_flows/app_flow_enriched_<suffix>.md

Behavior:
  - Parses mermaid flow (if present) from the input .md and collects nodes/edges
  - Derives nodes/edges from locator's pages and nextPage
  - Produces a unified, de-duplicated mermaid flowchart (TD) to --out
  - Exits non-zero with a clear message if required inputs are missing
"""

import argparse
import json
import re
from pathlib import Path
from typing import Iterable, Tuple, Dict, Set, List
import uuid
from .llm_client import LLMClient

try:
    from jinja2 import Template  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    Template = None  # type: ignore


def _read_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _extract_mermaid(md: str) -> str | None:
    # Find first ```mermaid ... ``` block
    m = re.search(r"```mermaid\s*(.*?)```", md, flags=re.DOTALL | re.IGNORECASE)
    if m:
        return m.group(1).strip()
    return None

def fix_shapes(text: str) -> str:
    """
    Fix malformed shapes such as:
      N0[(Start]
      N1([Page]
      N2[(Something))
    → Normalizes to valid shapes:
      Circle nodes → ((Text))
      Rectangle    → [Text]
    """
    lines = []
    for line in text.splitlines():
        stripped = line.strip()

        # Fix N0[(Start]
        m = re.match(r"^(\w+)\s*\[\((.+)\)\]?$", stripped)
        if m:
            node, lbl = m.groups()
            lines.append(f"{node}(( {lbl.strip()} ))")
            continue

        # Fix N0([Start]
        m = re.match(r"^(\w+)\s*\(\[(.+)\]\)?$", stripped)
        if m:
            node, lbl = m.groups()
            lines.append(f"{node}(( {lbl.strip()} ))")
            continue

        # Fix bracket mismatch like N0[(Start]
        if "[(" in stripped or "([“" in stripped or "([" in stripped:
            # extract text inside []
            label_m = re.findall(r"\[(.*)\]", stripped)
            if label_m:
                lbl = label_m[0].strip()
                node = stripped.split("[")[0].strip()
                lines.append(f"{node}(( {lbl} ))")
                continue

        lines.append(line)
    return "\n".join(lines)

def sanitize_mermaid(text: str) -> str:
    """
    1. Keeps only the first mermaid block
    2. Fixes {Decision: X} → d123{"X"}
    3. Removes accidental ``` blocks
    """
    if not text:
        return ""

    # Extract only first mermaid content if a fenced block exists
    m = re.search(r"```mermaid\s*(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if m:
        text = m.group(1).strip()
    else:
        text = text.strip()

    # --- Fix {Decision: Something} and {Something?} ---
    def fix_decision(m):
        inner = m.group(1).strip()
        inner = re.sub(r'^[Dd]ecision\s*:\s*', '', inner)
        node_id = "d" + uuid.uuid4().hex[:6]
        return f'{node_id}{{"{inner}"}}'

    text = re.sub(r"\{([^{}]+)\}", fix_decision, text)

    # --- Rename `end`/`END`/`End` used as a node identifier ---
    # `end` is a reserved Mermaid keyword (case-insensitive; closes `subgraph`
    # blocks). Using it as a node id makes the parser abort the diagram. Rename
    # only when it appears as an identifier (definition / edge target / edge
    # source). Display text inside labels (e.g. `[End]`) is preserved.
    text = re.sub(r'(?<![A-Za-z0-9_])(?:END|End|end)(?=[(\[{])', 'ENDNODE', text)
    text = re.sub(r'(?<=>\s)(?:END|End|end)(?![A-Za-z0-9_])', 'ENDNODE', text)
    text = re.sub(r'(?<![A-Za-z0-9_])(?:END|End|end)(?=\s+[-=.])', 'ENDNODE', text)

    # Remove any markdown fences
    text = text.replace("```", "").strip()
    return text

# --- 2. Fix raw decision braces like `{X?}` OR `{Decision: X}` ---
def fix_decision(match):
    inner = match.group(1).strip()
    # Remove "Decision:" prefix if present
    inner = re.sub(r'^[Dd]ecision\s*:\s*', '', inner)
    node_id = "d" + uuid.uuid4().hex[:6]
    return f'{node_id}{{"{inner}"}}'

    text = re.sub(r"\{([^{}]+)\}", fix_decision, text)

    # --- 3. Ensure no triple backticks accidentally remain ---
    text = text.replace("```", "").strip()

    return text

def _parse_nodes_edges(mermaid: str) -> Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]:
    # Returns (nodes[id,label], edges[(src_label, dst_label)]) preserving input order
    id_to_label: Dict[str, str] = {}
    nodes: List[Tuple[str, str]] = []
    edges: List[Tuple[str, str]] = []

    if not mermaid:
        return nodes, edges

    for line in mermaid.splitlines():
        line = line.strip()
        if not line or line.startswith(("%%", "flowchart")):
            continue

        # Inline node definitions anywhere in the line, e.g. A[Start], D{Decision}, B(Action)
        for nid, lbl in re.findall(r"([A-Za-z0-9_]+)\s*\[(.*?)\]", line):
            if nid not in id_to_label:
                label = lbl.strip()
                id_to_label[nid] = label
                nodes.append((nid, label))
        for nid, lbl in re.findall(r"([A-Za-z0-9_]+)\s*\{(.*?)\}", line):
            if nid not in id_to_label:
                label = lbl.strip()
                id_to_label[nid] = label
                nodes.append((nid, label))
        for nid, lbl in re.findall(r"([A-Za-z0-9_]+)\s*\((.*?)\)", line):
            if nid not in id_to_label:
                label = lbl.strip()
                id_to_label[nid] = label
                nodes.append((nid, label))

        # Standalone node like: A[Login]
        m_node = re.match(r"^([A-Za-z0-9_]+)\s*\[(.*?)\]\s*$", line)
        if m_node:
            node_id, label = m_node.group(1), m_node.group(2).strip()
            if node_id not in id_to_label:
                id_to_label[node_id] = label
                nodes.append((node_id, label))
            continue

        # Edge like: A --> B  or  A -- text --> B
        m_edge = re.match(r"^([A-Za-z0-9_]+)\s*--[^>]*?-->\s*([A-Za-z0-9_]+)\s*$", line)
        if not m_edge:
            m_edge = re.match(r"^([A-Za-z0-9_]+)\s*-->\s*([A-Za-z0-9_]+)\s*$", line)
        if m_edge:
            a, b = m_edge.group(1), m_edge.group(2)
            a_label = id_to_label.get(a, a)
            b_label = id_to_label.get(b, b)
            edges.append((a_label, b_label))
            # Ensure nodes list has entries even if not declared
            if a not in id_to_label:
                id_to_label[a] = a
                nodes.append((a, a))
            if b not in id_to_label:
                id_to_label[b] = b
                nodes.append((b, b))
            continue
    return nodes, edges


def _edges_from_locator(locator: dict) -> Tuple[List[str], List[Tuple[str, str]]]:
    pages = locator.get("pages", {}) or {}
    page_names: List[str] = []
    edges: List[Tuple[str, str]] = []
    for name, data in pages.items():
        if name not in page_names:
            page_names.append(name)
        nxt = (data or {}).get("nextPage")
        if nxt:
            edges.append((name, nxt))
            if nxt not in page_names:
                page_names.append(nxt)
    return page_names, edges


def _dedup_preserve_order(items: Iterable[Tuple[str, str]] | Iterable[str]) -> list:
    seen: Set = set()
    out = []
    for it in items:
        key = it
        if isinstance(it, tuple):
            key = (it[0], it[1])
        if key in seen:
            continue
        seen.add(key)
        out.append(it)
    return out


def _to_mermaid(nodes_labels: List[str], edges_labels: List[Tuple[str, str]]) -> str:
    # Assign simple IDs N0..Nn for output; labels are page names
    id_map: Dict[str, str] = {}
    lines: List[str] = ["flowchart TD"]
    for idx, label in enumerate(nodes_labels):
        node_id = f"N{idx}"
        id_map[label] = node_id
        lines.append(f"  {node_id}[{label}]")
    for a, b in edges_labels:
        if a not in id_map or b not in id_map:
            # should not happen, but guard
            continue
        lines.append(f"  {id_map[a]} --> {id_map[b]}")
    return "\n".join(lines)


def _load_model_prompt(project: Path | None, override_path: str | None) -> str:
    """Load prompt for LLM-based enrichment.

    Search order (if override_path is not provided):
    1) <project>/prompts/model/app_flow_enriched.prompt
    2) <repo_root>/prompts/model/app_flow_enriched.prompt
    """
    if override_path:
        p = Path(override_path)
        if p.exists():
            return p.read_text(encoding="utf-8")

    candidates = []
    if project is not None:
        candidates.append(project / "prompts" / "model" / "app_flow_enriched.prompt")

    repo_root = Path(__file__).resolve().parent.parent
    candidates.append(repo_root / "prompts" / "model" / "app_flow_enriched.prompt")

    for c in candidates:
        if c.exists():
            return c.read_text(encoding="utf-8")

    return ""


def _load_model_template(project: Path | None, override_path: str | None) -> str | None:
    """Load Jinja2 template for the enriched flow output, if available."""
    if override_path:
        p = Path(override_path)
        if p.exists():
            return p.read_text(encoding="utf-8")

    bases = []
    if project is not None:
        bases.append(project / "templates" / "model")

    repo_root = Path(__file__).resolve().parent.parent
    bases.append(repo_root / "templates" / "model")

    for base in bases:
        t = base / "app_flow_enriched.md.jinja"
        if t.exists():
            return t.read_text(encoding="utf-8")

    return None


def _render_output_md(
    project: Path | None,
    mermaid: str,
    locator_path: Path,
    in_md_path: Path,
    template_text: str | None,
) -> str:
    """Render the enriched flow Markdown, using template if available."""
    if template_text and Template is not None:
        return Template(template_text).render(
            mermaid=mermaid,
            locator_name=locator_path.name,
            input_flow_name=in_md_path.name,
        )

    # Fallback: previous hard-coded format
    header = f"<!-- Enriched from {locator_path.name} + {in_md_path.name} -->\n\n"
    return f"{header}```mermaid\n{mermaid}\n```\n"

def _llm_enrich(
    locator: Dict,
    input_md: str,
    input_mermaid: str,
    auto_mermaid: str,
    *,
    project: Path | None,
    llm_provider: str | None,
    prompt_override: str | None,
    scenario_suffix: str | None,
) -> str | None:
    """Optionally refine/merge the auto-generated mermaid using an LLM.

    Returns the refined mermaid body (without fences) or None on failure / if
    LLM is not configured.
    """
    if not llm_provider:
        return None

    prompt_text = _load_model_prompt(project, prompt_override)
    if not prompt_text:
        return None

    try:
        pages_only = locator.get("pages") or {}
    except Exception:
        pages_only = locator

    locator_json = json.dumps(pages_only, indent=2)

    filled = prompt_text.format(
        scenario_suffix=scenario_suffix or "",
        flow_markdown=input_md,
        original_mermaid=input_mermaid or "",
        auto_mermaid=auto_mermaid,
        locator_json=locator_json,
    )

    messages = [
        {
            "role": "system",
            "content": (
                "You are an expert in producing a single, valid Mermaid flowchart.\n"
                "STRICT RULES:\n"
                "- Output ONLY one Mermaid flowchart (inside ```mermaid).\n"
                "- Use ONLY valid shapes: [Text], (Text), ((Text)), {\"Text\"}.\n"
                "- NEVER output nodes like [(Start] or ([Node].\n"
                "- NEVER output multiple mermaid blocks.\n"
                "- NEVER output diagrams other than flowcharts.\n"
                "- NEVER output API calls, sequence diagrams, component graphs.\n"
                "- Decision nodes MUST use the syntax: id{\"Question?\"}\n"
                "- NEVER output raw braces like {Decision: Something}.\n"
                ),
        },
        {"role": "user", "content": filled},
    ]

    try:
        client = LLMClient(provider_override=llm_provider)

        # TEXT MODE – no JSON coercion
        resp = client.chat(messages=messages)

        out = (resp.get("choices") or [{}])[0].get("message", {}).get("content")
        if not isinstance(out, str):
            return None
        text = out.strip()
        if not text:
            return None

        # Extract + sanitize + fix shapes
        m = re.search(r"```mermaid\s*(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
        raw = m.group(1).strip() if m else text.strip()

        clean = sanitize_mermaid(raw)
        clean = fix_shapes(clean)
        return clean

    except Exception:
        return None


def enrich(
    locator_path: Path,
    in_md_path: Path,
    out_md_path: Path,
    *,
    project: Path | None = None,
    llm: str | None = None,
    prompt_path: str | None = None,
    template_path: str | None = None,
    scenario_suffix: str | None = None,
) -> None:
    locator = _read_json(locator_path)
    md_text = in_md_path.read_text(encoding="utf-8")

    input_mermaid = _extract_mermaid(md_text) or ""
    in_nodes, in_edges = _parse_nodes_edges(input_mermaid)

    loc_nodes, loc_edges = _edges_from_locator(locator)

    # Union and dedup by label
    nodes_labels = [label for _, label in in_nodes] + [lbl for lbl in loc_nodes]
    nodes_labels = _dedup_preserve_order(nodes_labels)

    edges_labels = in_edges + loc_edges
    edges_labels = _dedup_preserve_order(edges_labels)

    auto_mermaid = _to_mermaid(nodes_labels, edges_labels)

    # Optionally refine/merge via LLM
    mermaid_out = _llm_enrich(
        locator,
        md_text,
        input_mermaid,
        auto_mermaid,
        project=project,
        llm_provider=llm,
        prompt_override=prompt_path,
        scenario_suffix=scenario_suffix,
    ) or auto_mermaid

    template_text = _load_model_template(project, template_path)
    out_md = _render_output_md(project, mermaid_out, locator_path, in_md_path, template_text)
    out_md_path.write_text(out_md, encoding="utf-8")
    print(f"✅ Enriched app flow written: {out_md_path}")


def main():
    ap = argparse.ArgumentParser(description="Enrich app flow with navigation locator transitions")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--locator", required=True)
    ap.add_argument("--in", dest="in_file", required=True)
    ap.add_argument("--out", dest="out_file", required=True)
    ap.add_argument(
        "--llm",
        required=False,
        help="LLM provider key from config/llm_config.json (e.g., openrouter, openai, azure)",
    )
    ap.add_argument(
        "--prompt",
        required=False,
        help="Optional path to a prompt file for LLM-based enrichment",
    )
    ap.add_argument(
        "--template",
        required=False,
        help="Optional path to a Jinja2 template for the enriched Markdown output",
    )
    args = ap.parse_args()

    project = Path(args.project)
    locator = Path(args.locator)
    in_md = Path(args.in_file)
    out_md = Path(args.out_file)

    if not project.exists():
        print(f"❌ Project not found: {project}")
        raise SystemExit(2)
    if not locator.exists():
        print(f"❌ Missing locator: {locator}")
        raise SystemExit(2)
    if not in_md.exists():
        print(f"❌ Missing input app flow: {in_md}")
        raise SystemExit(2)
    out_md.parent.mkdir(parents=True, exist_ok=True)

    enrich(
        locator,
        in_md,
        out_md,
        project=project,
        llm=getattr(args, "llm", None),
        prompt_path=getattr(args, "prompt", None),
        template_path=getattr(args, "template", None),
        scenario_suffix=getattr(args, "scenario_suffix", None),
    )


if __name__ == "__main__":
    main()

