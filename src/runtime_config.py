"""
runtime_config.py
Centralized configuration loader for MSS QE scripts.

This module provides a single point of access to all runtime configuration
values. It loads from config/runtime_config.json and provides typed getters
for each module's configuration.

Usage:
    from src.runtime_config import get_config, get_module_config

    # Get the entire config
    config = get_config()

    # Get module-specific config
    llm_cfg = get_module_config("llm_client")
    top_k = llm_cfg.get("default_top_k", 10)

    # Or use specific helper functions
    from src.runtime_config import (
        get_llm_temperature,
        get_retrieval_top_k,
        get_llm_retry_config,
        ...
    )
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

# Cache for loaded config
_CONFIG_CACHE: Optional[Dict[str, Any]] = None
_CONFIG_PATH: Optional[Path] = None

DEFAULT_CONFIG_PATH = "config/runtime_config.json"


def _find_config_path() -> Path:
    """Find the runtime_config.json file.
    
    Search order:
    1. RUNTIME_CONFIG_PATH environment variable
    2. Relative to this file's parent (src/../config/runtime_config.json)
    3. Relative to current working directory
    """
    # Check environment variable first
    env_path = os.environ.get("RUNTIME_CONFIG_PATH")
    if env_path:
        p = Path(env_path)
        if p.exists():
            return p
    
    # Try relative to this module
    module_root = Path(__file__).resolve().parent.parent
    config_path = module_root / "config" / "runtime_config.json"
    if config_path.exists():
        return config_path
    
    # Try relative to CWD
    cwd_path = Path.cwd() / "config" / "runtime_config.json"
    if cwd_path.exists():
        return cwd_path
    
    # Return default path (may not exist, will create empty config)
    return config_path


def get_config(reload: bool = False) -> Dict[str, Any]:
    """Load and return the full runtime configuration.
    
    Args:
        reload: If True, force reload from disk even if cached.
    
    Returns:
        The full configuration dictionary.
    """
    global _CONFIG_CACHE, _CONFIG_PATH
    
    if _CONFIG_CACHE is not None and not reload:
        return _CONFIG_CACHE
    
    _CONFIG_PATH = _find_config_path()
    
    if not _CONFIG_PATH.exists():
        print(f"[runtime_config] WARNING: Config file not found at {_CONFIG_PATH}, using defaults")
        _CONFIG_CACHE = {}
        return _CONFIG_CACHE
    
    try:
        _CONFIG_CACHE = json.loads(_CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[runtime_config] WARNING: Failed to load config from {_CONFIG_PATH}: {e}")
        _CONFIG_CACHE = {}
    
    return _CONFIG_CACHE


def get_module_config(module_name: str) -> Dict[str, Any]:
    """Get configuration for a specific module.
    
    Args:
        module_name: The module key in the config (e.g., 'llm_client', 'retrieval')
    
    Returns:
        The module's configuration dictionary, or empty dict if not found.
    """
    config = get_config()
    return config.get(module_name, {})


# ============================================================================
# LLM Client Configuration
# ============================================================================

def get_llm_default_temperature() -> float:
    """Get the default temperature for LLM requests."""
    cfg = get_module_config("llm_client")
    return float(cfg.get("default_temperature", 0.2))


def get_llm_json_temperature() -> float:
    """Get the temperature for JSON mode LLM requests."""
    cfg = get_module_config("llm_client")
    return float(cfg.get("json_mode_temperature", 0.0))


def get_llm_retry_config() -> Dict[str, Any]:
    """Get the retry policy configuration."""
    cfg = get_module_config("llm_client")
    defaults = {
        "max_retries": 3,
        "initial_delay_ms": 500,
        "max_delay_ms": 10000,
        "backoff_multiplier": 2.0,
        "jitter_ms": 250,
        "retry_on_status": [429, 500, 502, 503, 504],
        "retry_on_timeout": True
    }
    return {**defaults, **cfg.get("retry", {})}


def get_llm_timeout_config() -> Dict[str, int]:
    """Get the timeout configuration."""
    cfg = get_module_config("llm_client")
    defaults = {
        "connect_timeout": 30,
        "read_timeout": 120
    }
    return {**defaults, **cfg.get("timeout", {})}


def get_llm_chunking_config() -> Dict[str, Any]:
    """Get the chunking policy configuration."""
    cfg = get_module_config("llm_client")
    defaults = {
        "enabled": True,
        "max_chunk_chars": 12000,
        "overlap_chars": 200,
        "join_strategy": "concatenate",
        "hard_limit_chars": 48000
    }
    return {**defaults, **cfg.get("chunking", {})}


def get_llm_azure_overrides() -> Dict[str, Any]:
    """Get Azure-specific override configuration."""
    cfg = get_module_config("llm_client")
    defaults = {
        "max_chunk_chars": 2000,
        "read_timeout": 300
    }
    return {**defaults, **cfg.get("azure_overrides", {})}


def get_llm_json_budget_chars() -> int:
    """Get the character budget for JSON mode prompts."""
    cfg = get_module_config("llm_client")
    return int(cfg.get("json_safe_budget_chars", 32000))


# ============================================================================
# Retrieval Configuration
# ============================================================================

def get_retrieval_default_top_k() -> int:
    """Get the default top_k for retrieval queries."""
    cfg = get_module_config("retrieval")
    return int(cfg.get("default_top_k", 10))


def get_retrieval_keyword_top_k() -> int:
    """Get the top_k for keyword extraction."""
    cfg = get_module_config("retrieval")
    return int(cfg.get("keyword_extraction_top_k", 20))


def get_embedding_timeout() -> int:
    """Get the timeout for embedding requests."""
    cfg = get_module_config("retrieval")
    return int(cfg.get("embedding_timeout", 60))


# ============================================================================
# Embedding Client Configuration
# ============================================================================

def get_embedding_timeout_single() -> int:
    """Get timeout for single embedding requests."""
    cfg = get_module_config("embedding_client")
    return int(cfg.get("request_timeout_single", 60))


def get_embedding_timeout_batch() -> int:
    """Get timeout for batch embedding requests."""
    cfg = get_module_config("embedding_client")
    return int(cfg.get("request_timeout_batch", 120))


# ============================================================================
# MCP Connector Configuration
# ============================================================================

def get_mcp_default_timeout() -> int:
    """Get the default timeout for MCP requests."""
    cfg = get_module_config("mcp_connector")
    return int(cfg.get("default_timeout", 60))


# ============================================================================
# Codegen to JSON Configuration
# ============================================================================

def get_codegen_step_gap() -> int:
    """Get the step gap threshold for detecting new runs."""
    cfg = get_module_config("codegen_to_json")
    return int(cfg.get("step_gap_for_new_run", 10))


# ============================================================================
# Generator Module Configurations
# ============================================================================

def get_generate_app_flow_top_k() -> int:
    """Get top_k for generate_app_flow retrieval."""
    cfg = get_module_config("generate_app_flow")
    return int(cfg.get("retrieval_top_k", 1))


def get_generate_business_rules_top_k() -> int:
    """Get top_k for generate_business_rules retrieval."""
    cfg = get_module_config("generate_business_rules")
    return int(cfg.get("retrieval_top_k", 2))


def get_generate_roles_top_k() -> int:
    """Get top_k for generate_roles retrieval."""
    cfg = get_module_config("generate_roles")
    return int(cfg.get("retrieval_top_k", 2))


def get_generate_scenario_doc_config() -> Dict[str, int]:
    """Get configuration for generate_scenario_doc."""
    cfg = get_module_config("generate_scenario_doc")
    return {
        "retrieval_top_k": int(cfg.get("retrieval_top_k", 2)),
        "keyword_extraction_top_k": int(cfg.get("keyword_extraction_top_k", 15))
    }


def get_generate_ts_tc_initial_temperature() -> float:
    """Get temperature for generate_ts_tc_initial."""
    cfg = get_module_config("generate_ts_tc_initial")
    return float(cfg.get("llm_temperature", 0.0))


def get_generate_ts_tc_enriched_temperature() -> float:
    """Get temperature for generate_ts_tc_enriched."""
    cfg = get_module_config("generate_ts_tc_enriched")
    return float(cfg.get("llm_temperature", 0.2))


def get_generate_navigation_locator_config() -> Dict[str, Any]:
    """Get configuration for generate_navigation_locator."""
    cfg = get_module_config("generate_navigation_locator")
    return {
        "llm_temperature": float(cfg.get("llm_temperature", 0.2)),
        "matching": {
            "header_weight": float(cfg.get("matching", {}).get("header_weight", 0.6)),
            "body_weight": float(cfg.get("matching", {}).get("body_weight", 0.25)),
            "button_weight": float(cfg.get("matching", {}).get("button_weight", 0.15)),
            "header_override_threshold": float(cfg.get("matching", {}).get("header_override_threshold", 0.9)),
            "min_match_score": float(cfg.get("matching", {}).get("min_match_score", 0.6)),
            "min_header_score": float(cfg.get("matching", {}).get("min_header_score", 0.8))
        }
    }


def get_generate_navigation_locator_temperature() -> float:
    """Get temperature for generate_navigation_locator."""
    cfg = get_module_config("generate_navigation_locator")
    return float(cfg.get("llm_temperature", 0.2))


def get_gherkin_from_tstc_temperature() -> float:
    """Get temperature for gherkin_from_tstc."""
    cfg = get_module_config("gherkin_from_tstc")
    return float(cfg.get("llm_temperature", 0.1))


def get_steps_from_gherkin_temperature() -> float:
    """Get temperature for steps_from_gherkin."""
    cfg = get_module_config("steps_from_gherkin")
    return float(cfg.get("llm_temperature", 0.1))


def get_specs_from_pom_temperature() -> float:
    """Get temperature for specs_from_pom."""
    cfg = get_module_config("specs_from_pom")
    return float(cfg.get("llm_temperature", 0.0))


def get_enrich_navigation_locator_temperature() -> float:
    """Get temperature for enrich_navigation_locator."""
    cfg = get_module_config("enrich_navigation_locator")
    return float(cfg.get("llm_temperature", 0.2))


# ============================================================================
# Utility for updating config at runtime (for testing/debugging)
# ============================================================================

def update_config_value(module: str, key: str, value: Any, nested_key: Optional[str] = None) -> None:
    """Update a configuration value at runtime (in-memory only).
    
    Args:
        module: The module name (e.g., 'llm_client')
        key: The configuration key
        value: The new value
        nested_key: Optional nested key for nested dictionaries
    
    Note: This only affects the in-memory cache, not the file.
    """
    config = get_config()
    if module not in config:
        config[module] = {}
    
    if nested_key:
        if key not in config[module]:
            config[module][key] = {}
        config[module][key][nested_key] = value
    else:
        config[module][key] = value


def save_config(path: Optional[str] = None) -> None:
    """Save the current config to disk.
    
    Args:
        path: Optional path to save to. If None, uses the loaded config path.
    """
    global _CONFIG_PATH
    
    config = get_config()
    save_path = Path(path) if path else _CONFIG_PATH
    
    if save_path is None:
        save_path = _find_config_path()
    
    save_path.parent.mkdir(parents=True, exist_ok=True)
    save_path.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"[runtime_config] Saved config to {save_path}")
