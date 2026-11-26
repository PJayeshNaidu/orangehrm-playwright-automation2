"""
llm_telemetry.py
Reusable telemetry for LLM calls:
- Writes JSON files under prompt_logs/: individual_prompts/, runs/, token_usage/
- Can be used by Streamlit app and CLI tools

Environment knobs:
- MSS_QE_PROJECT_NAME: project label (defaults to repo folder name)

API:
- start_run(agent_name, document_type, llm_profile, run_configuration=None) -> ctx dict
- log_individual_prompt(ctx, llm_provider, model_name, messages, response_text, usage=None, extra_meta=None) -> prompt_file_path
- update_run_with_prompt(ctx, prompt_file_path, usage=None, status="success", documents_processed_delta=0) -> None
- write_run(ctx) -> None
- write_token_usage_summary(ctx) -> None

Note: For interactive apps, call update_run_with_prompt after each LLM call; we
continuously refresh the run and token summary files so you can inspect them live.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone

# ---------- Paths and helpers ----------

BASE_DIR = Path("prompt_logs")
INDIVIDUAL_DIR = BASE_DIR / "individual_prompts"
RUNS_DIR = BASE_DIR / "runs"
TOKEN_DIR = BASE_DIR / "token_usage"


def _ensure_dirs() -> None:
    for p in (INDIVIDUAL_DIR, RUNS_DIR, TOKEN_DIR):
        p.mkdir(parents=True, exist_ok=True)


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _utc_iso(dt: Optional[datetime] = None) -> str:
    return (dt or _utc_now()).isoformat()


def _run_id_from(dt: Optional[datetime] = None) -> str:
    d = (dt or _utc_now())
    return d.strftime("%Y%m%d_%H%M%S")


def get_project_name() -> str:
    return os.environ.get("MSS_QE_PROJECT_NAME") or Path.cwd().name


# ---------- Run context lifecycle ----------

def start_run(
    agent_name: str,
    document_type: str,
    llm_profile: str,
    run_configuration: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Create and persist a new run context; also write initial run + token files."""
    _ensure_dirs()
    ts_start_dt = _utc_now()
    run_id = _run_id_from(ts_start_dt)
    ctx: Dict[str, Any] = {
        "run_id": run_id,
        "timestamp_start": _utc_iso(ts_start_dt),
        "timestamp_end": None,
        "duration_seconds": 0,
        "agent_name": agent_name,
        "document_type": document_type,
        "status": "in_progress",
        "cumulative_token_usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
        "prompt_logs": [],
        "total_llm_calls": 0,
        "documents_processed": 0,
        "llm_profile": llm_profile,
        "folder": (run_configuration or {}).get("folder"),
        "project_name": get_project_name(),
        "run_configuration": run_configuration or {},
        # Internal
        "_run_file": str((RUNS_DIR / f"run_{run_id}.json").resolve()),
        "_token_file": str((TOKEN_DIR / f"token_usage_summary_{run_id}.json").resolve()),
        "_ts_start_dt": ts_start_dt,
    }
    write_run(ctx)
    write_token_usage_summary(ctx)
    return ctx


# ---------- Prompt logging ----------

def _extract_usage_fields(usage: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    if not usage:
        return {
            "prompt_tokens": None,
            "completion_tokens": None,
            "total_tokens": None,
            "estimation_method": "unknown",
        }
    # Support various providers (OpenAI/OpenRouter/Azure) naming
    pt = usage.get("prompt_tokens") or usage.get("input_tokens")
    ct = usage.get("completion_tokens") or usage.get("output_tokens")
    tt = usage.get("total_tokens") or (pt + ct if isinstance(pt, int) and isinstance(ct, int) else None)
    return {
        "prompt_tokens": pt,
        "completion_tokens": ct,
        "total_tokens": tt,
        "estimation_method": "api_metadata",
    }


def _messages_text(messages: List[Dict[str, Any]]) -> str:
    parts: List[str] = []
    for m in messages:
        c = m.get("content")
        if isinstance(c, str):
            parts.append(c)
        elif isinstance(c, list):
            # OpenAI style content parts
            for seg in c:
                if isinstance(seg, dict) and isinstance(seg.get("text"), str):
                    parts.append(seg["text"])
    return "\n\n".join(parts)


def log_individual_prompt(
    ctx: Dict[str, Any],
    *,
    llm_provider: str,
    model_name: Optional[str],
    messages: List[Dict[str, Any]],
    response_text: str,
    usage: Optional[Dict[str, Any]] = None,
    extra_meta: Optional[Dict[str, Any]] = None,
) -> str:
    """Write one individual prompt log JSON; return absolute file path."""
    _ensure_dirs()
    ts = _utc_iso()
    prompt_text = _messages_text(messages)
    data: Dict[str, Any] = {
        "timestamp": ts,
        "project": ctx.get("project_name") or get_project_name(),
        "agent": ctx.get("agent_name"),
        "document_type": ctx.get("document_type"),
        "llm_provider": llm_provider,
        "model_name": model_name,
        "prompt_length": len(prompt_text),
        "response_length": len(response_text or ""),
        "response_preview": (response_text or "")[:600],
        "token_usage": _extract_usage_fields(usage),
    }
    if extra_meta:
        # Merge extra metadata (e.g., database/schema/object_name, session_id, etc.)
        data.update(extra_meta)

    # File name pattern: {agent}_response_{run_id}_{idx:03d}.json
    idx = (len(ctx.get("prompt_logs") or []) + 1)
    fname = f"{ctx.get('agent_name','agent')}_response_{ctx.get('run_id')}_{idx:03d}.json"
    fpath = (INDIVIDUAL_DIR / fname).resolve()
    fpath.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(fpath)


# ---------- Run updates and summaries ----------

def _accumulate_usage(total: Dict[str, Any], usage: Optional[Dict[str, Any]]) -> None:
    if not usage:
        return
    pt = usage.get("prompt_tokens") or usage.get("input_tokens")
    ct = usage.get("completion_tokens") or usage.get("output_tokens")
    if isinstance(pt, int):
        total["prompt_tokens"] = int(total.get("prompt_tokens", 0)) + pt
    if isinstance(ct, int):
        total["completion_tokens"] = int(total.get("completion_tokens", 0)) + ct
    if isinstance(total.get("prompt_tokens"), int) and isinstance(total.get("completion_tokens"), int):
        total["total_tokens"] = total["prompt_tokens"] + total["completion_tokens"]


def update_run_with_prompt(
    ctx: Dict[str, Any],
    prompt_file_path: str,
    usage: Optional[Dict[str, Any]] = None,
    *,
    status: str = "success",
    documents_processed_delta: int = 0,
) -> None:
    ctx.setdefault("prompt_logs", []).append(str(Path(prompt_file_path).resolve()))
    ctx["total_llm_calls"] = int(ctx.get("total_llm_calls", 0)) + 1
    ctx["documents_processed"] = int(ctx.get("documents_processed", 0)) + int(documents_processed_delta)
    _accumulate_usage(ctx.setdefault("cumulative_token_usage", {}), usage)
    # Update timestamps/duration
    ts_end_dt = _utc_now()
    ctx["timestamp_end"] = _utc_iso(ts_end_dt)
    start_dt: datetime = ctx.get("_ts_start_dt") or _utc_now()
    ctx["duration_seconds"] = int((ts_end_dt - start_dt).total_seconds())
    ctx["status"] = status
    write_run(ctx)
    write_token_usage_summary(ctx)


def write_run(ctx: Dict[str, Any]) -> None:
    run_json = {
        "run_id": ctx.get("run_id"),
        "timestamp_start": ctx.get("timestamp_start"),
        "timestamp_end": ctx.get("timestamp_end"),
        "duration_seconds": ctx.get("duration_seconds", 0),
        "agent_name": ctx.get("agent_name"),
        "document_type": ctx.get("document_type"),
        "status": ctx.get("status", "in_progress"),
        "cumulative_token_usage": ctx.get("cumulative_token_usage", {}),
        "prompt_logs": ctx.get("prompt_logs", []),
        "total_llm_calls": ctx.get("total_llm_calls", 0),
        "documents_processed": ctx.get("documents_processed", 0),
        "llm_profile": ctx.get("llm_profile"),
        "folder": ctx.get("folder"),
    }
    Path(ctx.get("_run_file")).write_text(json.dumps(run_json, indent=2, ensure_ascii=False), encoding="utf-8")


def write_token_usage_summary(ctx: Dict[str, Any]) -> None:
    totals = ctx.get("cumulative_token_usage", {})
    run_duration = f"{ctx.get('duration_seconds', 0)}s"
    agent = ctx.get("agent_name")
    doc = ctx.get("document_type")
    summary = {
        "run_timestamp": ctx.get("timestamp_start"),
        "project_name": ctx.get("project_name"),
        "agents_run": [agent] if agent else [],
        "run_configuration": {
            "llm_profile": ctx.get("llm_profile"),
            **(ctx.get("run_configuration") or {}),
        },
        "total_token_usage": totals,
        "by_agent": {agent: totals} if agent else {},
        "by_document_type": {doc: totals} if doc else {},
        "run_duration": run_duration,
        "total_llm_calls": ctx.get("total_llm_calls", 0),
    }
    Path(ctx.get("_token_file")).write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

