"""
llm_client.py
Unified, provider-agnostic LLM client with config-driven retries,
timeouts, rate-limit handling, telemetry, and optional chunked prompting.

Supported providers: openrouter (default), openai, azure
Config file: config/llm_config.json (override path via ctor)
Runtime config: config/runtime_config.json (for tunable parameters)
"""
from __future__ import annotations

import json
import os
import time
import logging
import random
import inspect
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from dotenv import load_dotenv
import requests

# Import runtime configuration
try:
    from .runtime_config import (
        get_llm_default_temperature,
        get_llm_retry_config,
        get_llm_timeout_config,
        get_llm_chunking_config,
        get_llm_azure_overrides,
        get_llm_json_budget_chars,
    )
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

# Optional telemetry; will be used if available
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

LOGGER = logging.getLogger("mss_qe.llm_client")

DEFAULT_LLM_CONFIG_PATH = "config/llm_config.json"


# ---------------------------------------------------------------------
# Policy dataclasses
# ---------------------------------------------------------------------


@dataclass
class RetryPolicy:
    max_retries: int = 3
    initial_delay_ms: int = 500
    max_delay_ms: int = 10_000
    backoff_multiplier: float = 2.0
    jitter_ms: int = 250
    retry_on_status: Tuple[int, ...] = (429, 500, 502, 503, 504)
    retry_on_timeout: bool = True

    @staticmethod
    def from_cfg(cfg: Dict[str, Any]) -> "RetryPolicy":
        r = cfg or {}
        # Try runtime config first, then fall back to provided cfg
        if _HAS_RUNTIME_CONFIG:
            runtime_cfg = get_llm_retry_config()
            r = {**runtime_cfg, **r}  # cfg overrides runtime for explicit settings
        return RetryPolicy(
            max_retries=int(r.get("max_retries", 3)),
            initial_delay_ms=int(r.get("initial_delay_ms", 500)),
            max_delay_ms=int(r.get("max_delay_ms", 10_000)),
            backoff_multiplier=float(r.get("backoff_multiplier", 2.0)),
            jitter_ms=int(r.get("jitter_ms", 250)),
            retry_on_status=tuple(r.get("retry_on_status", [429, 500, 502, 503, 504])),
            retry_on_timeout=bool(r.get("retry_on_timeout", True)),
        )


@dataclass
class TimeoutPolicy:
    connect_timeout: int = 30
    read_timeout: int = 120

    @staticmethod
    def from_cfg(cfg: Dict[str, Any]) -> "TimeoutPolicy":
        t = cfg or {}
        # Try runtime config first, then fall back to provided cfg
        if _HAS_RUNTIME_CONFIG:
            runtime_cfg = get_llm_timeout_config()
            t = {**runtime_cfg, **t}  # cfg overrides runtime for explicit settings
        return TimeoutPolicy(
            connect_timeout=int(t.get("connect_timeout", 30)),
            read_timeout=int(t.get("read_timeout", 120)),
        )


@dataclass
class ChunkingPolicy:
    enabled: bool = True
    max_chunk_chars: int = 12_000
    overlap_chars: int = 200
    join_strategy: str = "concatenate"  # reserved for future (e.g., json merge)
    hard_limit_chars: int = 48_000  # absolute safety valve

    @staticmethod
    def from_cfg(cfg: Dict[str, Any]) -> "ChunkingPolicy":
        c = cfg or {}
        # Try runtime config first, then fall back to provided cfg
        if _HAS_RUNTIME_CONFIG:
            runtime_cfg = get_llm_chunking_config()
            c = {**runtime_cfg, **c}  # cfg overrides runtime for explicit settings
        return ChunkingPolicy(
            enabled=bool(c.get("enabled", True)),
            max_chunk_chars=int(c.get("max_chunk_chars", 12_000)),
            overlap_chars=int(c.get("overlap_chars", 200)),
            join_strategy=str(c.get("join_strategy", "concatenate")),
            hard_limit_chars=int(c.get("hard_limit_chars", 48_000)),
        )


# ---------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------


def _load_json(path: Optional[str]) -> Dict[str, Any]:
    """Load JSON config from path, falling back to DEFAULT_LLM_CONFIG_PATH."""
    if not path:
        path = os.getenv("LLM_CONFIG_PATH", DEFAULT_LLM_CONFIG_PATH)
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"LLM config not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def _env(key: str, default: Optional[str] = None) -> Optional[str]:
    return os.environ.get(key, default)


def _strip_code_fences(text: str) -> str:
    text = (text or "").strip()
    if text.startswith("```"):
        first_newline = text.find("\n")
        if first_newline != -1:
            text = text[first_newline + 1 :]
    if text.endswith("```"):
        text = text[: text.rfind("```")]
    return text.strip()


# ---------------------------------------------------------------------
# Main client
# ---------------------------------------------------------------------


class LLMClient:
    """
    Config-driven LLM client.

    - Reads policies and provider blocks from llm_config.json
    - Performs retries with backoff/jitter
    - Falls back to chunked prompting when payloads are too large or provider errors
    - Generic across Azure OpenAI, OpenAI, and OpenRouter
    - Integrates with llm_telemetry (run, prompt, token usage) in hybrid mode:
      * If run_metadata contains ctx, reuse that run
      * Otherwise create a new run per chat() call
    """

    def __init__(
        self,
        config_path: str = DEFAULT_LLM_CONFIG_PATH,
        *,
        provider_override: Optional[str] = None,
        model_override: Optional[str] = None,
    ) -> None:
        # Load .env so API keys like OPENROUTER_API_KEY, OPENAI_API_KEY, AZURE_LLM_API_KEY are available
        load_dotenv()

        cfg = _load_json(config_path)

        # Back-compat: allow top-level keys or nested "providers" block.
        providers = cfg.get("providers") or cfg

        self.provider = (provider_override or cfg.get("default_provider") or "openrouter").lower()

        # Policies (top-level "policies")
        pol = cfg.get("policies", {})
        self.retry = RetryPolicy.from_cfg(pol.get("retry", {}))
        self.timeout = TimeoutPolicy.from_cfg(pol.get("timeout", {}))
        self.chunking = ChunkingPolicy.from_cfg(pol.get("chunking", {}))

        # Provider config
        prov_cfg = providers.get(self.provider, {})

        # Model resolution with override
        self.model = (
            model_override
            or prov_cfg.get("model")
            or prov_cfg.get("default_model")
            or "gpt-4o-mini"
        )

        self.base_url = prov_cfg.get("base_url")
        # Support base_url_env pattern for Azure
        base_url_env = prov_cfg.get("base_url_env")
        if base_url_env:
            self.base_url = _env(base_url_env) or self.base_url
        self.endpoint = prov_cfg.get("endpoint")  # may be None; will derive below
        self.api_version = prov_cfg.get("api_version")
        self.deployment = prov_cfg.get("deployment") or prov_cfg.get("deployment_name")
        self.extra_headers = prov_cfg.get("extra_headers", {})

        # API key resolution
        api_env_key = prov_cfg.get("env_api_key") or prov_cfg.get("api_key_env")
        if not api_env_key:
            api_env_key = {
                "openrouter": "OPENROUTER_API_KEY",
                "openai": "OPENAI_API_KEY",
                "azure": "AZURE_LLM_API_KEY",
            }.get(self.provider, "")
        self.api_key = _env(api_env_key, "")

        # Derive endpoint if not provided explicitly
        if not self.endpoint:
            if self.provider == "openrouter":
                base = self.base_url or "https://openrouter.ai/api/v1"
                self.endpoint = f"{base}/chat/completions"
            elif self.provider == "openai":
                base = self.base_url or "https://api.openai.com/v1"
                self.endpoint = f"{base}/chat/completions"
            elif self.provider == "azure":
                base = self.base_url or _env("AZURE_LLM_ENDPOINT") or ""
                if not base:
                    raise ValueError("Azure endpoint not configured (base_url or AZURE_LLM_ENDPOINT).")
                dep = self.deployment or _env("AZURE_LLM_DEPLOYMENT") or self.model
                ver = self.api_version or _env("AZURE_LLM_API_VERSION") or "2024-06-01"
                self.endpoint = f"{base}/openai/deployments/{dep}/chat/completions?api-version={ver}"
            else:
                raise ValueError(f"Unknown provider: {self.provider}")

        # Adjust defaults for Azure safety if necessary
        if self.provider == "azure":
            # Get Azure overrides from runtime config
            if _HAS_RUNTIME_CONFIG:
                azure_cfg = get_llm_azure_overrides()
                azure_max_chunk = azure_cfg.get("max_chunk_chars", 2000)
                azure_read_timeout = azure_cfg.get("read_timeout", 300)
            else:
                azure_max_chunk = 2000
                azure_read_timeout = 300
            
            # Keep chunks small for Azure
            if self.chunking.max_chunk_chars > 4000:
                self.chunking.max_chunk_chars = azure_max_chunk
            # Allow more time for read
            if self.timeout.read_timeout < 180:
                self.timeout.read_timeout = azure_read_timeout

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def chat(
        self,
        *,
        messages: List[Dict[str, Any]],
        temperature: float = None,
        response_format: Optional[Dict[str, Any]] = None,
        force_json: bool = False,
        system_prompt: Optional[str] = None,
        run_metadata: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """
        Send a chat completion request with retries and optional chunking.

        Default behavior (backwards compatible):
        - Returns an OpenAI-style dict:
          {
            "choices": [
              {
                "index": 0,
                "message": {"role": "assistant", "content": "..."},
                "finish_reason": "stop"
              }
            ],
            "usage": {...}
          }

        JSON-safe behavior:
        - If force_json=True → NEVER use chunking.
        - Always do a single `_attempt_request` with retries.
        - If too large → shrink prompt automatically.
        - Guarantees valid JSON or `{}` when suppress_json_errors=True.
        """
        # Get default temperature from runtime config if not specified
        if temperature is None:
            if _HAS_RUNTIME_CONFIG:
                temperature = get_llm_default_temperature()
            else:
                temperature = 0.2
        # prepend system prompt if exists
        msgs = list(messages)
        if system_prompt:
            msgs = [{"role": "system", "content": system_prompt}] + msgs

        # 🔥 PATCH: JSON MODE — NO CHUNKING, EVER.
        if force_json:
            return self._json_safe_single_shot(msgs)


        if not isinstance(messages, list) or not messages:
            raise ValueError("messages must be a non-empty list")

        # Prepend system prompt if given
        msgs = list(messages)
        if system_prompt:
            msgs = [{"role": "system", "content": system_prompt}] + msgs

        resp_fmt = response_format

        # ----- Hybrid run context (Option C) via llm_telemetry -----
        ctx = None
        agent_name, document_type = self._resolve_run_names(run_metadata)

        if _HAS_TELEMETRY:
            # If caller passed an existing ctx in run_metadata, reuse it
            provided_ctx = None
            if run_metadata and isinstance(run_metadata.get("ctx"), dict):
                provided_ctx = run_metadata.get("ctx")

            if provided_ctx is not None:
                ctx = provided_ctx
                # Ensure agent/document are filled if missing
                ctx.setdefault("agent_name", agent_name)
                ctx.setdefault("document_type", document_type)
            else:
                # Auto-create a new run context for this chat call
                try:
                    llm_profile = f"{self.provider}_{self.model}"
                    # Use run_metadata as part of run_configuration, excluding any ctx object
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
                    LOGGER.warning("Failed to start LLM telemetry run: %r", e)
                    ctx = None

        # ----- Primary single-shot attempt -----
        ok, result, fatal = self._attempt_request(msgs, temperature, resp_fmt)
        usage = None
        final_data: Dict[str, Any]

        if ok:
            final_data = result
            usage = result.get("usage") if isinstance(result, dict) else None
        else:
            if fatal:
                # Fatal error – log & raise
                self._log_error("Single-shot fatal error", result)
                if ctx and _HAS_TELEMETRY:
                    try:
                        llm_update_run(ctx, prompt_file_path="", usage=None, status="failed")
                    except Exception:
                        pass
                raise result

            # Chunked fallback (only if enabled)
            if not self.chunking.enabled:
                self._log_error("Single-shot failed and chunking disabled", result)
                if ctx and _HAS_TELEMETRY:
                    try:
                        llm_update_run(ctx, prompt_file_path="", usage=None, status="failed")
                    except Exception:
                        pass
                raise result

            print(f"[llm] Single-shot failed ({type(result).__name__}). Falling back to chunked prompting.")
            LOGGER.warning(
                "[llm] Single-shot failed (%s). Falling back to chunked prompting.",
                type(result).__name__,
            )
            final_data = self._chunked_chat(msgs, temperature, resp_fmt)
            usage = final_data.get("usage")

        # ----- Telemetry logging for final result (per LLM call) -----
        if ctx and _HAS_TELEMETRY:
            try:
                response_text = self._extract_text(final_data)
                # Do not pass ctx itself inside extra_meta
                extra_meta = {k: v for k, v in (run_metadata or {}).items() if k != "ctx"}
                ppath = llm_log_prompt(
                    ctx,
                    llm_provider=self.provider,
                    model_name=self.model,
                    messages=msgs,
                    response_text=response_text,
                    usage=usage,
                    extra_meta=extra_meta or {"program": agent_name},
                )
                llm_update_run(ctx, prompt_file_path=ppath, usage=usage, status="success")
            except Exception as e:
                LOGGER.warning("Failed to log LLM prompt/usage: %r", e)

        # ----- Token usage logging (console + logger) -----
        if isinstance(usage, dict):
            try:
                pt = usage.get("prompt_tokens")
                ct = usage.get("completion_tokens")
                tt = usage.get("total_tokens")
                print(
                    f"[llm] model={self.model} provider={self.provider} "
                    f"prompt_tokens={pt} completion_tokens={ct} total_tokens={tt}"
                )
                LOGGER.info(
                    "[llm] model=%s provider=%s prompt_tokens=%s completion_tokens=%s total_tokens=%s",
                    self.model,
                    self.provider,
                    pt,
                    ct,
                    tt,
                )
            except Exception:
                pass

        # ----- JSON-handling mode B: parse only if force_json=True -----
        if force_json:
            text = _strip_code_fences(self._extract_text(final_data))
            try:
                return json.loads(text)
            except json.JSONDecodeError as e:
                snippet = text[:300]
                msg = (
                    f"LLMClient.chat(force_json=True): Failed to parse JSON. "
                    f"Error={e}. Snippet={snippet!r}"
                )
                LOGGER.error(msg)
                raise ValueError(msg) from e

        # Default: return the raw OpenAI-style dict
        return final_data

    # ------------------------------------------------------------------
    # Internal mechanics
    # ------------------------------------------------------------------

    def _json_safe_single_shot(self, messages):
        """
        One-shot JSON request with:
        - Azure 429 retry/backoff
        - Prompt shrinking if oversized
        - Guaranteed valid JSON output
        - No chunking, no synthesis, no concatenation
        """

        # Serialize prompt to estimate size
        raw = json.dumps(messages)
        approx_tokens = max(1, len(raw) // 4)

        # Limit JSON prompts to ~8k tokens
        if approx_tokens > 8000:
            print("[llm] force_json=True → shrinking oversized prompt...")
            messages = self._shrink_json_prompt(messages)

        ok, data, fatal = self._attempt_request(messages, temperature=0.0, response_format=None)

        if not ok:
            if self.suppress_json_errors:
                print("[llm] JSON single-shot failed; returning {}")
                return {}
            raise data

        # extract content
        text = _strip_code_fences(self._extract_text(data)).strip()

        try:
            return json.loads(text)
        except Exception:
            if self.suppress_json_errors:
                print("[llm] Invalid JSON detected; returning {}")
                return {}
            raise

    def _shrink_json_prompt(self, messages):
        """
        Shrinks the user's message content to fit JSON limits.
        Keeps system + structure, truncates long text.
        """
        new_msgs = []
        # Get budget from runtime config
        if _HAS_RUNTIME_CONFIG:
            budget_chars = get_llm_json_budget_chars()
        else:
            budget_chars = 32000  # ~8k tokens

        for m in messages:
            text = m.get("content", "")
            if len(text) > budget_chars:
                text = text[:budget_chars]
            new_msgs.append({**m, "content": text})
            budget_chars -= len(text)
            if budget_chars <= 0:
                break

        return new_msgs

    def _attempt_request(
        self,
        messages: List[Dict[str, Any]],
        temperature: float,
        response_format: Optional[Dict[str, Any]],
    ) -> Tuple[bool, Any, bool]:
        """Attempt a single chat completion with retries.

        Returns (ok, result, fatal):
          - ok=True   → result is the response dict
          - ok=False  → result is the exception
          - fatal=True → do not try chunking (non-retryable)
        """
        last_exc: Optional[Exception] = None
        delay = self.retry.initial_delay_ms / 1000.0

        for attempt in range(self.retry.max_retries + 1):
            try:
                payload: Dict[str, Any] = {
                    "model": self.model,
                    "messages": messages,
                    "temperature": temperature,
                }
                if response_format:
                    payload["response_format"] = response_format

                headers = self._make_headers()
                timeout = (self.timeout.connect_timeout, self.timeout.read_timeout)

                t0 = time.perf_counter()
                r = requests.post(self.endpoint, headers=headers, json=payload, timeout=timeout)
                dt = time.perf_counter() - t0
                status = getattr(r, "status_code", None)
                LOGGER.info("[llm] POST %s -> %s in %.2fs", self.endpoint, status, dt)

                r.raise_for_status()
                data = r.json()
                if not isinstance(data, dict):
                    return True, data, False
                return True, data, False

            except requests.exceptions.ReadTimeout as e:
                last_exc = e
                LOGGER.warning(
                    "[llm] Read timeout after %.1fs (attempt %d/%d). Will %sretry.",
                    self.timeout.read_timeout,
                    attempt + 1,
                    self.retry.max_retries + 1,
                    "" if self.retry.retry_on_timeout else "not ",
                )
                print(
                    f"[llm] Timeout (attempt {attempt + 1}/{self.retry.max_retries + 1}). "
                    f"Waiting {delay:.1f}s before retry..."
                )
                if not self.retry.retry_on_timeout:
                    return False, e, True
                if attempt == self.retry.max_retries:
                    return False, e, False
                print(f"[llm] Rate limit hit → backing off {delay:.1f}s...")
                self._sleep_backoff(delay)
                delay = min(
                    delay * self.retry.backoff_multiplier,
                    self.retry.max_delay_ms / 1000.0,
                )

            except requests.exceptions.RequestException as e:
                last_exc = e
                status = getattr(getattr(e, "response", None), "status_code", None)
                # Debug: print response body for 400 errors
                resp_body = getattr(getattr(e, "response", None), "text", None)
                if status == 400 and resp_body:
                    print(f"[llm] 400 response body: {resp_body[:1000]}")
                LOGGER.warning(
                    "[llm] HTTP error on attempt %d/%d: %s (status=%s)",
                    attempt + 1,
                    self.retry.max_retries + 1,
                    repr(e),
                    status,
                )
                if status in self.retry.retry_on_status or (status is None and self.retry.retry_on_timeout):
                    if attempt == self.retry.max_retries:
                        return False, e, False
                    sleep_time = delay
                    if status == 429:
                        retry_after = None
                        if getattr(e, "response", None) is not None:
                            retry_after = e.response.headers.get("Retry-After") or e.response.headers.get("retry-after-ms")
                        if retry_after:
                            try:
                                sleep_time = max(float(retry_after), sleep_time)
                            except ValueError:
                                sleep_time = max(10.0, sleep_time)
                        else:
                            sleep_time = max(10.0, sleep_time)
                        print(f"[llm] Rate limit (429) hit. Backing off for {sleep_time:.1f}s...")
                    self._sleep_backoff(sleep_time)
                    delay = min(
                        delay * self.retry.backoff_multiplier,
                        self.retry.max_delay_ms / 1000.0,
                    )
                    continue
                # Fatal (e.g., 401, 403, 404)
                return False, e, True

            except Exception as e:
                last_exc = e
                LOGGER.error("[llm] Fatal error without HTTP response: %s", repr(e))
                return False, e, True

        return False, last_exc or RuntimeError("Unknown LLM error"), False

    # ------------------------------------------------------------------
    # Chunking & final merge
    # ------------------------------------------------------------------

    def _chunked_chat(
        self,
        messages: List[Dict[str, Any]],
        temperature: float,
        response_format: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Split the last user message into chunks and aggregate responses.

        - Chunks the input text
        - Gets a partial assistant answer for each chunk
        - Runs a final synthesis call to merge partials into ONE coherent answer
        - Returns a standard OpenAI-style response dict
        """
        # Find last user message content
        idx = None
        for i in range(len(messages) - 1, -1, -1):
            if messages[i].get("role") == "user":
                idx = i
                break
        if idx is None:
            raise RuntimeError("No user message to chunk")

        content = str(messages[idx].get("content") or "")

        # If content is small enough, try small-adjust retry
        if len(content) <= self.chunking.max_chunk_chars:
            return self._retry_small_adjust(messages, temperature, response_format)

        # Enforce hard limit
        if len(content) > self.chunking.hard_limit_chars:
            LOGGER.warning(
                "[llm] Truncating user content from %d to hard limit %d characters.",
                len(content),
                self.chunking.hard_limit_chars,
            )
            content = content[: self.chunking.hard_limit_chars]

        chunks = self._split_chunks(content, self.chunking.max_chunk_chars, self.chunking.overlap_chars)
        LOGGER.info("[llm] Chunking into %d parts", len(chunks))
        print(f"[llm] Chunking into {len(chunks)} parts...")

        partials: List[str] = []
        total = len(chunks)
        agg_usage: Dict[str, int] = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

        for ci, c in enumerate(chunks, 1):
            print(f"[llm] Processing chunk {ci}/{total}...")
            LOGGER.info("[llm] Processing chunk %d/%d", ci, total)

            part_msgs = list(messages)
            part_msgs[idx] = {
                "role": "user",
                "content": f"(This is chunk {ci}/{total} of the original user content.)\n{c}",
            }

            ok, data, fatal = self._attempt_request(part_msgs, temperature, response_format)
            if not ok:
                if fatal:
                    LOGGER.error("[llm] Fatal error while processing chunk %d: %s", ci, repr(data))
                    raise data
                LOGGER.warning("[llm] Non-fatal error for chunk %d: %s", ci, repr(data))
                print(f"[llm] Non-fatal error in chunk {ci}, continuing with remaining chunks.")
                continue

            text = self._extract_text(data)
            partials.append(text)
            usage = data.get("usage") if isinstance(data, dict) else None
            if isinstance(usage, dict):
                for k in ("prompt_tokens", "completion_tokens", "total_tokens"):
                    if k in usage and isinstance(usage[k], int):
                        agg_usage[k] = agg_usage.get(k, 0) + usage[k]

        if not partials:
            raise RuntimeError("All chunks failed; no partial responses to merge.")

        merged_text = self._final_synthesis_from_partials(partials, messages, temperature, response_format)

        # Wrap into OpenAI-like response
        return {
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": merged_text},
                    "finish_reason": "stop",
                }
            ],
            "usage": agg_usage,
        }

    def _final_synthesis_from_partials(
        self,
        partials: List[str],
        original_messages: List[Dict[str, Any]],
        temperature: float,
        response_format: Optional[Dict[str, Any]],
    ) -> str:
        """
        Generic final synthesis step:
        - Takes partial assistant responses
        - Asks the model to combine them into a single, coherent final answer
        - Works for both JSON or plain text prompts.
        """
        print("[llm] Performing final synthesis from partial chunk responses...")
        LOGGER.info("[llm] Performing final synthesis from %d partial responses", len(partials))

        # Best-effort: recover original user prompt
        user_content = ""
        for msg in original_messages:
            if msg.get("role") == "user":
                user_content = str(msg.get("content") or "")
                break

        synthesis_prompt = (
            "You previously attempted to answer a user's request, but the answer "
            "had to be generated in multiple parts due to size or system limits.\n\n"
            "Now you will be given ALL partial assistant responses.\n\n"
            "Your task:\n"
            "- Combine them into ONE SINGLE, coherent final answer.\n"
            "- Follow the ORIGINAL instructions from the user prompt.\n"
            "- If the original instructions requested JSON, output ONE valid JSON object "
            "conforming to that schema (no extra text or commentary).\n"
            "- If the original instructions requested plain text, output plain text.\n"
            "- Do NOT say that you merged or summarized chunks.\n"
            "- Do NOT include any explanation about the process.\n\n"
            "Original user prompt:\n"
            f"{user_content}\n\n"
            "Partial assistant responses:\n"
        )

        for i, p in enumerate(partials, 1):
            synthesis_prompt += f"\n--- Partial {i} ---\n{p}\n"

        synthesis_msgs = [
            {
                "role": "system",
                "content": "You are a careful assistant that must output a SINGLE final answer.",
            },
            {
                "role": "user",
                "content": synthesis_prompt,
            },
        ]

        ok, data, fatal = self._attempt_request(synthesis_msgs, temperature, response_format)
        if not ok:
            if fatal:
                raise data
            LOGGER.warning("[llm] Final synthesis failed, falling back to naive concatenation.")
            print("[llm] Final synthesis failed, falling back to naive concatenation.")
            return "\n".join(partials)

        return self._extract_text(data)

    # ------------------------------------------------------------------
    # Helper methods
    # ------------------------------------------------------------------

    def _retry_small_adjust(
        self,
        messages: List[Dict[str, Any]],
        temperature: float,
        response_format: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        For borderline cases where content length is near the limit,
        retry with slightly reduced temperature and increased read timeout.
        """
        orig_ct = self.timeout.connect_timeout
        orig_rt = self.timeout.read_timeout
        self.timeout = TimeoutPolicy(connect_timeout=orig_ct, read_timeout=orig_rt + 60)

        print("[llm] Retrying with adjusted timeout and slightly lower temperature...")
        LOGGER.info("[llm] Retrying with adjusted timeout and slightly lower temperature.")

        ok, data, fatal = self._attempt_request(messages, max(0.0, temperature - 0.1), response_format)
        # Restore timeout
        self.timeout = TimeoutPolicy(connect_timeout=orig_ct, read_timeout=orig_rt)

        if ok:
            return data
        if fatal:
            raise data
        raise RuntimeError("Chunking not enabled or retry failed")

    def _split_chunks(self, text: str, size: int, overlap: int) -> List[str]:
        if size <= 0:
            return [text]
        chunks: List[str] = []
        i = 0
        n = len(text)
        while i < n:
            end = min(i + size, n)
            chunks.append(text[i:end])
            if end == n:
                break
            i = max(end - overlap, i + 1)
        return chunks

    def _make_headers(self) -> Dict[str, str]:
        if self.provider == "openrouter":
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }
            if "x-title" in self.extra_headers:
                headers["X-Title"] = self.extra_headers["x-title"]
            return headers

        if self.provider == "openai":
            return {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }

        if self.provider == "azure":
            return {
                "api-key": self.api_key,
                "Content-Type": "application/json",
            }

        return {"Content-Type": "application/json"}

    def _extract_text(self, data: Any) -> str:
        try:
            if isinstance(data, dict):
                return data.get("choices", [{}])[0].get("message", {}).get("content") or ""
            return ""
        except Exception:
            try:
                return json.dumps(data)
            except Exception:
                return ""

    def _sleep_backoff(self, base_delay_s: float) -> None:
        jitter = random.uniform(0, self.retry.jitter_ms / 1000.0)
        time.sleep(min(base_delay_s + jitter, self.retry.max_delay_ms / 1000.0))

    def _resolve_run_names(self, run_metadata: Optional[Dict[str, Any]]) -> Tuple[str, str]:
        """Determine agent_name and document_type for telemetry/logging (auto-detect caller)."""
        agent_name = "generic_llm_call"
        document_type = "generic_llm_document"

        if run_metadata:
            agent_name = run_metadata.get("agent_name", agent_name)
            document_type = run_metadata.get("document_type", document_type)
            return agent_name, document_type

        # Auto-detect caller module based on call stack
        try:
            # frame 0 = _resolve_run_names, 1 = chat, 2 = caller of chat
            frameinfo = inspect.stack()[2]
            fname = frameinfo.filename
            agent_name = Path(fname).stem or agent_name
        except Exception:
            pass

        return agent_name, document_type

    def _log_error(self, prefix: str, exc: Exception) -> None:
        msg = f"{prefix}: {exc!r}"
        print(f"[llm] {msg}")
        LOGGER.error("[llm] %s", msg)

    # Convenience: expose provider/model for telemetry
    @property
    def provider_name(self) -> str:
        return self.provider

    @property
    def model_name(self) -> str:
        return self.model

    def __repr__(self) -> str:
        return f"LLMClient(provider={self.provider}, model={self.model}, endpoint={self.endpoint})"
