"""
retrieval.py
Generic, production-ready retrieval module with:
- Telemetry integration (Option C hybrid: caller ctx or auto-run)
- Config-driven embeddings model (config/embeddings_config.json)
- Runtime config for tunable parameters (config/runtime_config.json)
- Clear progress and error messages
- Robust Lance/lancedb fallback handling
- Cosine similarity scoring
- Auto agent-name from caller (consistent with LLMClient)
"""

from __future__ import annotations

import os
import re
import inspect
from pathlib import Path
from typing import List, Tuple, Optional, Dict, Any

from .embedding_client import EmbeddingsClient  # type: ignore

import logging
LOGGER = logging.getLogger("mss_qe.retrieval")

# Import runtime configuration
try:
    from .runtime_config import (
        get_retrieval_default_top_k,
        get_retrieval_keyword_top_k,
    )
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

# -----------------------------------------------------------------------------
# Optional telemetry
# -----------------------------------------------------------------------------
try:
    from .llm_telemetry import (
        start_run as llm_start_run,
        log_individual_prompt as llm_log_prompt,
        update_run_with_prompt as llm_update_run,
    )
    _HAS_TELEMETRY = True
except Exception:
    llm_start_run = llm_log_prompt = llm_update_run = None
    _HAS_TELEMETRY = False

# -----------------------------------------------------------------------------
# Keyword extraction utilities (unchanged)
# -----------------------------------------------------------------------------

_STOP = {
    "the","and","with","that","this","for","into","from","have","has","are","was","were","will","shall",
    "user","users","page","pages","step","steps","click","fill","enter","select","press","type"
}

def extract_keywords(text: str, top_k: int = None) -> List[str]:
    # Get default from runtime config if not specified
    if top_k is None:
        if _HAS_RUNTIME_CONFIG:
            top_k = get_retrieval_keyword_top_k()
        else:
            top_k = 20
    
    words = re.findall(r"[A-Za-z][A-Za-z0-9_]+", text or "")
    freq = {}
    for w in words:
        lw = w.lower()
        if lw in _STOP or len(lw) < 3:
            continue
        freq[lw] = freq.get(lw, 0) + 1
    return [w for w, _ in sorted(freq.items(), key=lambda t: (-t[1], t[0]))[:top_k]]

# -----------------------------------------------------------------------------
# Vector math
# -----------------------------------------------------------------------------

def _cosine(a: List[float], b: List[float]) -> float:
    if not a or not b or len(a) != len(b):
        return -1.0
    import math
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return -1.0
    return dot / (na * nb)

# -----------------------------------------------------------------------------
# Lance / lancedb reader (improved)
# -----------------------------------------------------------------------------

def _read_lance_table(dataset_dir: Path):
    """Try reading Lance dataset via lancedb, then fallback to lance plugin."""

    import pyarrow as pa  # type: ignore

    if not dataset_dir.exists():
        raise FileNotFoundError(f"Embeddings dataset not found: {dataset_dir.resolve()}")

    table = None
    lancedb_err: Exception | None = None

    # --- Try lancedb first ---
    try:
        import lancedb
        db_dir = dataset_dir.parent
        table_name = dataset_dir.stem if dataset_dir.suffix == ".lance" else dataset_dir.name
        db = lancedb.connect(str(db_dir))
        tbl = db.open_table(table_name)

        if hasattr(tbl, "to_arrow"):
            table = tbl.to_arrow()
        else:
            df = tbl.to_pandas()
            table = pa.Table.from_pandas(df, preserve_index=False)

        LOGGER.info("[retrieval] Loaded dataset via lancedb")
    except Exception as e:
        lancedb_err = e
        table = None

    # --- Fallback to lance plugin ---
    if table is None:
        try:
            import lance  # type: ignore
            ds_fn = getattr(lance, "dataset", None)
            if ds_fn is None:
                raise AttributeError("lance.dataset API not available")
            ds_obj = ds_fn(str(dataset_dir))
            table = ds_obj.to_table()
            LOGGER.info("[retrieval] Loaded dataset via lance plugin")
        except Exception as e:
            raise RuntimeError(
                f"Failed to read Lance dataset at {dataset_dir} — "
                f"lancedb_error={lancedb_err} | lance_error={e}"
            )

    return table

# -----------------------------------------------------------------------------
# Vector similarity search
# -----------------------------------------------------------------------------

def _query_lance_by_vector(
    dataset_dir: Path,
    query_vec: List[float],
    top_k: int
) -> List[str]:

    table = _read_lance_table(dataset_dir)

    colnames = table.column_names
    lower = [c.lower() for c in colnames]

    # --- Find text col ---
    text_col = None
    for cand in ("chunk_text", "text", "chunk", "content", "document"):
        if cand in lower:
            text_col = colnames[lower.index(cand)]
            break
    if not text_col:
        import pyarrow as pa
        for cname in colnames:
            if pa.types.is_string(table[cname].type):
                text_col = cname
                break
    if not text_col:
        raise RuntimeError("No text column found in dataset.")

    # --- Find vector col ---
    import pyarrow as pa
    vector_col = None
    for cname in colnames:
        t = table[cname].type
        if pa.types.is_fixed_size_list(t) or pa.types.is_list(t):
            if pa.types.is_floating(t.value_type):
                vector_col = cname
                break
    if not vector_col and "vector" in lower:
        vector_col = colnames[lower.index("vector")]

    if not vector_col:
        raise RuntimeError("No vector column found in dataset.")

    texts = table[text_col].to_pylist()
    vectors = table[vector_col].to_pylist()

    if not vectors:
        raise RuntimeError("Dataset contains no vector rows.")

    dim = len(vectors[0])
    if len(query_vec) != dim:
        raise ValueError(
            f"Embedding dimension mismatch: query={len(query_vec)} dataset={dim}. "
            f"Update embedding model or regenerate embeddings."
        )

    # --- Compute cosine sims ---
    scored: List[Tuple[float, str]] = []
    for tx, vec in zip(texts, vectors):
        if not isinstance(tx, str):
            continue
        if not isinstance(vec, list):
            try:
                vec = list(vec)
            except Exception:
                continue

        s = _cosine(query_vec, [float(x) for x in vec])
        scored.append((s, tx))

    scored.sort(key=lambda t: t[0], reverse=True)
    return [tx for score, tx in scored[:top_k] if score > 0]

# -----------------------------------------------------------------------------
# Telemetry helper
# -----------------------------------------------------------------------------

def _auto_agent_name() -> str:
    try:
        frame = inspect.stack()[2]
        return Path(frame.filename).stem
    except Exception:
        return "retrieval_generic"

# -----------------------------------------------------------------------------
# Public API — main function
# -----------------------------------------------------------------------------

def get_relevant_chunks(
    project: str,
    query_text: str,
    top_k: int = None,
    embeddings_path: Optional[str] = None,
    embed_config: Optional[str] = None,
    embed_provider: Optional[str] = None,
    embed_model: Optional[str] = None,
    *,
    run_metadata: Optional[Dict[str, Any]] = None,
) -> List[str]:
    """
    Retrieve top_k relevant text chunks by cosine similarity over Lance embeddings.

    Enhancements vs original:
    - Uses config/embeddings_config.json
    - Uses EmbeddingsClient (provider/model override)
    - Full progress logs
    - Hybrid telemetry (Option C)
    - Clear error messages
    - Runtime config for default top_k
    """
    # Get default top_k from runtime config if not specified
    if top_k is None:
        if _HAS_RUNTIME_CONFIG:
            top_k = get_retrieval_default_top_k()
        else:
            top_k = 10

    # ---------------------------------------------------------------------
    # Resolve dataset path
    # ---------------------------------------------------------------------
    pr = Path(project)

    dataset_dir = (
        Path(embeddings_path)
        if embeddings_path
        else pr / "functional" / "functional_doc_embeddings.lance"
    )

    print(f"[retrieval] Using embeddings dataset: {dataset_dir}")

    if not dataset_dir.exists():
        raise FileNotFoundError(
            f"[retrieval] embeddings dataset not found at {dataset_dir.resolve()}"
        )

    # ---------------------------------------------------------------------
    # Telemetry run context
    # Option C: reuse caller ctx if provided
    # ---------------------------------------------------------------------
    ctx = None
    agent_name = (run_metadata or {}).get("agent_name") or _auto_agent_name()
    document_type = (run_metadata or {}).get("document_type") or "retrieval_vector_search"

    if _HAS_TELEMETRY:
        # If caller passed ctx, reuse it
        provided_ctx = None
        if run_metadata and isinstance(run_metadata.get("ctx"), dict):
            provided_ctx = run_metadata["ctx"]

        if provided_ctx:
            ctx = provided_ctx
        else:
            try:
                llm_profile = "embeddings-retrieval"
                run_conf = {"program": agent_name}
                if run_metadata:
                    filtered = {k: v for k, v in run_metadata.items() if k != "ctx"}
                    run_conf.update(filtered)

                ctx = llm_start_run(
                    agent_name=agent_name,
                    document_type=document_type,
                    llm_profile=llm_profile,
                    run_configuration=run_conf,
                )
            except Exception as e:
                print(f"[retrieval] WARNING: telemetry start_run failed: {e}")
                ctx = None

    # ---------------------------------------------------------------------
    # Generate embedding for query
    # ---------------------------------------------------------------------
    cfg_path = embed_config or "config/embeddings_config.json"
    print(f"[retrieval] Loading embedding config: {cfg_path}")

    client = EmbeddingsClient(
        config_path=cfg_path,
        provider_override=embed_provider,
        model_override=embed_model
    )

    print("[retrieval] Generating query embedding...")
    try:
        qvec = client.embed_one(query_text)
    except Exception as e:
        msg = f"[retrieval] ERROR: embedding generation failed: {e}"
        print(msg)
        LOGGER.error(msg)
        if ctx and _HAS_TELEMETRY:
            llm_update_run(ctx, prompt_file_path="", usage=None, status="failed")
        raise

    print(f"[retrieval] Embedding generated, dimension = {len(qvec)}")

    # ---------------------------------------------------------------------
    # Query Lance
    # ---------------------------------------------------------------------
    print("[retrieval] Querying Lance dataset via cosine similarity...")
    try:
        chunks = _query_lance_by_vector(dataset_dir, qvec, top_k)
    except Exception as e:
        msg = f"[retrieval] ERROR: Lance query failed: {e}"
        print(msg)
        LOGGER.error(msg)
        if ctx and _HAS_TELEMETRY:
            llm_update_run(ctx, prompt_file_path="", usage=None, status="failed")
        raise

    print(f"[retrieval] Retrieved {len(chunks)} relevant chunks.")
    LOGGER.info("[retrieval] Retrieved %d chunks", len(chunks))

    # ---------------------------------------------------------------------
    # Telemetry logging (prompt = query_text, response = retrieved chunks)
    # ---------------------------------------------------------------------
    if ctx and _HAS_TELEMETRY:
        try:
            response_text = "\n---\n".join(chunks) or "(no retrieved chunks)"
            ppath = llm_log_prompt(
                ctx,
                llm_provider="retrieval",
                model_name="vector_search",
                messages=[{"role": "user", "content": query_text}],
                response_text=response_text,
                usage={"total_chunks": len(chunks)},
                extra_meta={"retrieval_top_k": top_k},
            )
            llm_update_run(ctx, prompt_file_path=ppath, usage=None, status="success")
        except Exception as e:
            print(f"[retrieval] WARNING: telemetry logging failed: {e}")

    return chunks
