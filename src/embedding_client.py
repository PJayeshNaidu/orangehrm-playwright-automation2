"""
EmbeddingClient
Provider-agnostic embeddings client configured via JSON (like llm_config).

Default config path: config/embeddings_config.json
Runtime config: config/runtime_config.json (for tunable parameters)
Supported providers:
- openai: POST {base_url}/embeddings
- azure:  POST {base_url}/openai/deployments/{deployment}/embeddings?api-version={api_version}

Environment variables for API keys are defined in the config file under api_key_env.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional
import requests
import logging

LOGGER = logging.getLogger("mss_qe.embeddings")

# Import runtime configuration
try:
    from .runtime_config import (
        get_embedding_timeout_single,
        get_embedding_timeout_batch,
    )
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False


# Minimal .env loader (similar to llm_client)
_DOTENV_LOADED = False

def _load_dotenv_file(env_path: Optional[str] = None) -> None:
    global _DOTENV_LOADED
    if _DOTENV_LOADED:
        return
    env_file = env_path or os.environ.get("DOTENV_PATH") or ".env"
    try:
        p = Path(env_file)
        if p.exists():
            for raw in p.read_text(encoding="utf-8").splitlines():
                line = raw.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and (k not in os.environ or os.environ.get(k, "") == ""):
                    os.environ[k] = v
            LOGGER.info("Loaded environment variables from %s", p)
    except Exception as e:
        LOGGER.warning("Failed to load .env file: %s", e)
    finally:
        _DOTENV_LOADED = True


def _normalize_provider(name: str) -> str:
    n = (name or "").strip().lower().replace("-", "")
    if n in ("openai",):
        return "openai"
    if n in ("azure", "azureopenai", "msazure"):
        return "azure"
    return name


class EmbeddingsClient:
    def __init__(self, config_path: str = "config/embeddings_config.json", provider_override: Optional[str] = None, model_override: Optional[str] = None):
        _load_dotenv_file()
        cfg = json.loads(Path(config_path).read_text(encoding="utf-8")) if Path(config_path).exists() else {}
        providers = cfg.get("providers", {})
        prov_raw = provider_override or os.environ.get("EMBEDDINGS_PROVIDER") or cfg.get("provider", "azure")
        self.provider = _normalize_provider(prov_raw)
        # base fields
        if self.provider == "azure":
            self.base_url = os.environ.get("AZURE_EMBEDDINGS_ENDPOINT") or cfg.get("base_url") or providers.get(self.provider, {}).get("base_url")
        else:
            self.base_url = cfg.get("base_url") or providers.get(self.provider, {}).get("base_url")
        api_key_env = cfg.get("api_key_env") or providers.get(self.provider, {}).get("api_key_env")
        self.api_key = os.environ.get(api_key_env or "", "")
        self.model = model_override or cfg.get("model") or providers.get(self.provider, {}).get("default_model")
        # azure specifics
        if self.provider == "azure":
            self.azure_deployment = (model_override or os.environ.get("AZURE_EMBEDDINGS_DEPLOYMENT")
                                     or providers.get("azure", {}).get("deployment_name"))
            self.azure_api_version = os.environ.get("AZURE_EMBEDDINGS_API_VERSION") or providers.get("azure", {}).get("api_version", "2024-08-01-preview")
        else:
            self.azure_deployment = None
            self.azure_api_version = None

        if not self.api_key:
            raise RuntimeError(f"Missing embeddings API key in environment for provider '{self.provider}'.")
        if not self.base_url:
            raise RuntimeError("Missing base_url for embeddings provider (set in config or environment).")

        if self.provider == "openai":
            self.endpoint = f"{self.base_url}/embeddings"
            self.headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        elif self.provider == "azure":
            base = self.base_url.rstrip("/")
            dep = self.azure_deployment
            ver = self.azure_api_version
            if not dep:
                raise RuntimeError("Azure embeddings deployment_name not set (use model_override or AZURE_EMBEDDINGS_DEPLOYMENT).")
            if not ver:
                raise RuntimeError("Azure embeddings api_version not set in config or AZURE_EMBEDDINGS_API_VERSION.")
            self.endpoint = f"{base}/openai/deployments/{dep}/embeddings?api-version={ver}"
            self.headers = {"api-key": self.api_key, "Content-Type": "application/json"}
        else:
            raise ValueError(f"Unsupported embeddings provider: {self.provider}")

    def embed_one(self, text: str) -> List[float]:
        if not text:
            return []
        if self.provider == "openai":
            payload = {"model": self.model, "input": [text]}
        elif self.provider == "azure":
            # Azure uses deployment in URL; 'model' is ignored here
            payload = {"input": [text]}
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
        
        # Get timeout from runtime config
        if _HAS_RUNTIME_CONFIG:
            timeout = get_embedding_timeout_single()
        else:
            timeout = 60
        
        r = requests.post(self.endpoint, headers=self.headers, json=payload, timeout=timeout)
        r.raise_for_status()
        js = r.json()
        data = js.get("data") or []
        if not data:
            raise RuntimeError("Embeddings API returned no data")
        vec = data[0].get("embedding")
        if not isinstance(vec, list):
            raise RuntimeError("Invalid embedding format from provider")
        # Ensure floats
        return [float(x) for x in vec]

    def embed_many(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        if self.provider == "openai":
            payload = {"model": self.model, "input": texts}
        elif self.provider == "azure":
            payload = {"input": texts}
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
        
        # Get timeout from runtime config
        if _HAS_RUNTIME_CONFIG:
            timeout = get_embedding_timeout_batch()
        else:
            timeout = 120
        
        r = requests.post(self.endpoint, headers=self.headers, json=payload, timeout=timeout)
        r.raise_for_status()
        js = r.json()
        data = js.get("data") or []
        out: List[List[float]] = []
        for item in data:
            vec = item.get("embedding")
            if not isinstance(vec, list):
                raise RuntimeError("Invalid embedding format from provider")
            out.append([float(x) for x in vec])
        return out

