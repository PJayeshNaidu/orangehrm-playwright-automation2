"""
Generate roles_<suffix>.txt from scenario_<suffix>.txt and bindings.
- Uses Lance-aware retrieval (optional) to infer roles referenced in docs
- Supports Jinja template at templates/inspect/roles.txt.jinja
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Dict, List

from .retrieval import get_relevant_chunks  # type: ignore
from .llm_client import LLMClient  # type: ignore

try:
    from jinja2 import Template  # type: ignore
except Exception:
    Template = None  # type: ignore

ROLE_HINTS: Dict[str, List[str]] = {
    "EndUser": [
        "Can sign in and access assigned areas",
        "Can view relevant information",
        "Cannot access administrative settings",
    ],
    "Approver": [
        "Can review and approve or reject requests",
        "Can view approval history",
        "Cannot alter requester ownership",
    ],
    "Admin": [
        "Can manage users and permissions",
        "Can configure role-based access",
        "Cannot perform actions without audit logging",
    ],
}


def _read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def _discover_scenario(project: Path, suffix: str) -> Path:
    p = project / "functional" / "scenarios" / f"scenario_{suffix}.txt"
    if p.exists():
        return p
    raise FileNotFoundError(f"Expected scenario file not found: {p.resolve()}")


def _infer_roles(txt: str, ctx: List[str]) -> List[str]:
    hay = (txt + "\n\n" + "\n\n".join(ctx)).lower()
    found: List[str] = []
    if re.search(r"approv|approval|authoriz|sign[- ]?off", hay, re.I):
        found.append("Approver")
    if re.search(r"admin|administrator|operator|staff|manager|agent", hay, re.I):
        found.append("Admin")
    if re.search(r"user|customer|end ?user|member|participant", hay, re.I) or not found:
        found.append("EndUser")
    # unique preserve order
    seen, out = set(), []
    for r in found:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return out


def extract_roles_with_llm(client, scenario_text: str) -> list[str]:
    messages = [
        {
            "role": "system",
            "content": "You extract system roles from scenarios."
        },
        {
            "role": "user",
            "content": f"""
Extract all roles (actors) mentioned in the following scenario.

Rules:
- Only extract roles explicitly mentioned.
- Do NOT invent roles.
- Return a simple list.

Scenario:
{scenario_text}
"""
        }
    ]

    resp = client.chat(messages=messages)

    content = (resp.get("choices") or [{}])[0].get("message", {}).get("content", "")

    roles = [
        r.strip("- ").strip()
        for r in content.splitlines()
        if r.strip()
    ]

    return roles


def _load_template(project: Path) -> str | None:
    for base in (
        project / "templates" / "inspect",
        Path(__file__).resolve().parent.parent / "templates" / "inspect",
    ):
        p = base / "roles.txt.jinja"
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



def main():
    ap = argparse.ArgumentParser(description="Generate roles_<suffix>.md")
    ap.add_argument("--project", required=True)
    ap.add_argument("--scenario-suffix", required=True)
    ap.add_argument("--embeddings-path", required=False, help="Override path to functional_doc_embeddings.lance")
    ap.add_argument("--analysis-path", required=False, help="Path to functional_doc_analysis.json to use as fallback context")
    ap.add_argument("--prompt", required=False, help="Optional path to a prompt file")
    ap.add_argument("--llm", required=False, help="LLM provider key from config/llm_config.json (e.g., openrouter, openai, azure)")
    ap.add_argument("--embed-config", required=False, default="config/embeddings_config.json")
    ap.add_argument("--embed-provider", required=False)
    ap.add_argument("--embed-model", required=False)
    args = ap.parse_args()

    project = Path(args.project)
    suffix = args.scenario_suffix

    scen_path = _discover_scenario(project, suffix)
    txt = _read_text(scen_path)
    # Try embeddings retrieval, fallback to analysis JSON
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
        # lazy import to avoid lint errors if unused elsewhere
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
        ctx = _load_analysis_chunks(project, getattr(args, "analysis_path", None))


    # LLM path: if --llm is provided, use the roles prompt and context to generate document
    tpl = _load_template(project)
    prompt_text = _load_prompt(project, "roles", getattr(args, "prompt", None))

    content = None
    # Infer roles early so we can populate {roles_data} in the prompt
    # do not infer roles based on heuristics
    #roles_guess = _infer_roles(txt, ctx)


    # Use llm to extract roles/actors from scenario.txt file
    client = LLMClient(provider_override=args.llm)
    roles_guess = extract_roles_with_llm(client, txt)
    # avoid duplication of roles
    roles_guess = list(dict.fromkeys(r.title() for r in roles_guess))

    title = next((ln.strip() for ln in txt.splitlines() if ln.strip() and not ln.strip().startswith("-")), suffix)

    if getattr(args, "llm", None):
        roles_data = "\n".join(f"- {r}" for r in roles_guess)
        filled = (prompt_text or "").format(title=title, roles_data=roles_data)
        messages = [
            {"role": "system", "content": "You are an expert analyst. Produce Roles and Permissions as plain text. Return only the document."},
            {"role": "user", "content": f"{filled}\n\nScenario:\n{txt}\n\nRelevant context:\n" + "\n\n".join(ctx)},
        ]
        try:
            client = LLMClient(provider_override=args.llm)
            resp = client.chat(messages=messages)
            out = (resp.get("choices") or [{}])[0].get("message", {}).get("content")
            if isinstance(out, str) and out.strip():
                content = out.strip()
        except Exception as e:
            print(f"[generate_roles] LLM call failed: {e}")
            content = None

    if not content:
        if Template and tpl:
            content = Template(tpl).render(role_hints=ROLE_HINTS, roles=roles_guess, prompt=prompt_text)
        else:
            # Minimal exact-format fallback
            lines: List[str] = [title, ""]
            for role in roles_guess:
                header = role.upper()
                lines.append(header)
                perms = ROLE_HINTS.get(role, [])
                if not perms:
                    perms = [
                        "Can view relevant information",
                        "Cannot access administrative settings",
                    ]
                for perm in perms:
                    if not perm.lower().startswith(("can ", "cannot ")):
                        # ensure 'Can'/'Cannot' prefix
                        perm = ("Can " + perm).replace("Can Cannot ", "Cannot ")
                    lines.append(f"- {perm}")
                lines.append("")
            while lines and not lines[-1].strip():
                lines.pop()
            content = "\n".join(lines) + "\n"

    out_dir = project / "functional" / "roles"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"roles_{suffix}.md"
    out_path.write_text(content, encoding="utf-8")
    print(f"[OK] Wrote {out_path}")

    return




if __name__ == "__main__":
    main()

