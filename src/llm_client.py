"""
llm_client.py — facade with client-editable override support.

The full implementation lives in ``._llm_client_impl`` (compiled into the
packaged exe = the bundled default / fallback).  At import time this facade
optionally loads an EXTERNAL, editable implementation and rebinds ``LLMClient``
to it, so the LLM logic can be changed on a client machine WITHOUT rebuilding
the package.

Override resolution order:
  1. ``$QE_LLM_CLIENT_PATH``            — explicit path to a .py file
  2. ``<EXE_DIR>/overrides/llm_client.py`` — EXE_DIR from ``$QE_EXE_DIR`` (menu.py)

The override file must define a class named ``LLMClient``.  It is executed with
package context ``"src"``, so its relative imports (``from .runtime_config import
...``, ``from .llm_telemetry import ...``) and third-party imports (``requests``,
``dotenv``) resolve to the modules bundled for the default.  If the file is
absent, or fails to import, or lacks ``LLMClient``, the bundled default is used
and a warning is logged — the app keeps working.
"""
from __future__ import annotations

import os
import sys
import importlib.util
from pathlib import Path

# ── Bundled default implementation (fallback, compiled into the exe) ──────────
from ._llm_client_impl import *  # noqa: F401,F403  (preserve public surface)
from ._llm_client_impl import (  # noqa: F401  explicit public API used below
    LLMClient,
    RetryPolicy,
    TimeoutPolicy,
    ChunkingPolicy,
    LOGGER,
    DEFAULT_LLM_CONFIG_PATH,
)

_OVERRIDE_MODULE_NAME = "src.llm_client_override"


def _external_override_path() -> Path | None:
    """Return the path to an external llm_client override file, or None."""
    explicit = os.environ.get("QE_LLM_CLIENT_PATH")
    if explicit:
        return Path(explicit)
    exe_dir = os.environ.get("QE_EXE_DIR") or str(Path(__file__).resolve().parent.parent)
    return Path(exe_dir) / "overrides" / "llm_client.py"


def _load_external_llm_client():
    """Load ``LLMClient`` from the external override file, or None if unavailable."""
    ext = _external_override_path()
    if ext is None or not ext.is_file():
        return None
    spec = importlib.util.spec_from_file_location(_OVERRIDE_MODULE_NAME, str(ext))
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    # Run with package context "src" so the override's relative imports
    # (from .runtime_config / .llm_telemetry) resolve to the frozen src.* modules,
    # exactly as the bundled default does.
    mod.__package__ = "src"
    sys.modules[_OVERRIDE_MODULE_NAME] = mod
    try:
        spec.loader.exec_module(mod)
    except Exception:
        sys.modules.pop(_OVERRIDE_MODULE_NAME, None)
        raise
    return getattr(mod, "LLMClient", None)


try:
    _ext_cls = _load_external_llm_client()
    if _ext_cls is not None:
        LLMClient = _ext_cls  # noqa: F811  rebind to the editable implementation
        LOGGER.info("Using external llm_client override: %s", _external_override_path())
except Exception as _exc:  # never let a bad client edit crash startup
    LOGGER.warning(
        "External llm_client override failed to load (%s); using bundled default.",
        _exc,
    )
