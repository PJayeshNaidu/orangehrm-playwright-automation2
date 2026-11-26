#!/usr/bin/env python3
"""
llm_config_validate.py
----------------------
Lightweight validator for `config/llm_config.json` used by src.llm_client.LLMClient.

- Validates required keys and structure expected by llm_client.py
- Checks the active provider has `model`, `env_api_key`, and endpoint/base_url
- Confirms the API key environment variable is present (from .env or OS env)
- Prints a friendly summary + exit code 0/1

Usage:
  python llm_config_validate.py [--config config/llm_config.json] [--provider openrouter]

Notes:
  * No network calls are made.
  * This script does not import requests or hit any API.
"""
import os, json, sys, argparse
from pathlib import Path
from typing import Dict, Any, Tuple

OK = "✅"
WARN = "⚠️"
ERR = "❌"

REQUIRED_TOP = ["default_provider", "providers"]
REQUIRED_PROVIDER_KEYS = ["model", "env_api_key"]
SUGGESTED_POLICIES = {
    "retry": ["max_retries","initial_delay_ms","max_delay_ms","backoff_multiplier","jitter_ms","retry_on_status","retry_on_timeout"],
    "timeout": ["connect_timeout","read_timeout"],
    "chunking": ["enabled","max_chunk_chars","overlap_chars","join_strategy","hard_limit_chars"],
}

def load_config(path: Path) -> Dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"{ERR} Failed to read JSON: {path} -> {e}")
        sys.exit(1)

def check_top_level(cfg: Dict[str, Any]) -> Tuple[bool, str]:
    missing = [k for k in REQUIRED_TOP if k not in cfg]
    if missing:
        return False, f"{ERR} Missing top-level keys: {missing}"
    return True, f"{OK} Top-level keys present: {REQUIRED_TOP}"

def resolve_provider(cfg: Dict[str, Any], override: str|None) -> Tuple[str, Dict[str,Any], str]:
    default_provider = (override or cfg.get("default_provider") or "").strip().lower()
    if not default_provider:
        return "", {}, f"{ERR} 'default_provider' not set and no --provider override supplied."
    providers = cfg.get("providers") or {}
    prov = providers.get(default_provider) or {}
    if not prov:
        return "", {}, f"{ERR} Provider '{default_provider}' not found under 'providers'."
    return default_provider, prov, f"{OK} Using provider: {default_provider}"

def check_provider_block(provider: str, prov: Dict[str, Any]) -> Tuple[bool, list[str]]:
    msgs = []
    ok = True
    for k in REQUIRED_PROVIDER_KEYS:
        if k not in prov or not str(prov.get(k)).strip():
            ok = False
            msgs.append(f"{ERR} providers.{provider}.{k} is missing/empty")
        else:
            msgs.append(f"{OK} providers.{provider}.{k} = {prov.get(k)}")
    # Endpoint/base_url are recommended (client can derive defaults but better to be explicit)
    if not str(prov.get("endpoint","")).strip() and not str(prov.get("base_url","")).strip():
        msgs.append(f"{WARN} providers.{provider}.endpoint/base_url not set (client will derive defaults).")
    # Optional extras
    if "extra_headers" in prov and not isinstance(prov["extra_headers"], dict):
        ok = False
        msgs.append(f"{ERR} providers.{provider}.extra_headers must be an object if present.")
    return ok, msgs

def check_policies(cfg: Dict[str, Any]) -> Tuple[bool, list[str]]:
    msgs = []
    ok = True
    pol = cfg.get("policies")
    if not isinstance(pol, dict):
        msgs.append(f"{WARN} No 'policies' block found. Using llm_client defaults.")
        return True, msgs
    for section, keys in SUGGESTED_POLICIES.items():
        sec = pol.get(section)
        if not isinstance(sec, dict):
            msgs.append(f"{WARN} policies.{section} missing (client will use defaults).")
            continue
        missing = [k for k in keys if k not in sec]
        if missing:
            msgs.append(f"{WARN} policies.{section} missing keys: {missing} (defaults will apply)")
        else:
            msgs.append(f"{OK} policies.{section} looks good.")
    return ok, msgs

def check_env_key(env_var: str) -> Tuple[bool, str]:
    val = os.environ.get(env_var)
    if val:
        preview = val[:6] + "..." if len(val) > 6 else "***"
        return True, f"{OK} env {env_var} is set ({preview})"
    return False, f"{ERR} env {env_var} is NOT set. Ensure .env contains {env_var}=<your_key> or export it."

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/llm_config.json")
    ap.add_argument("--provider", default=None, help="Override provider (e.g., openrouter/openai/azure)")
    args = ap.parse_args()

    path = Path(args.config)
    if not path.exists():
        print(f"{ERR} Config not found: {path}")
        sys.exit(1)

    cfg = load_config(path)

    ok_top, msg_top = check_top_level(cfg)
    print(msg_top)
    if not ok_top:
        sys.exit(1)

    provider, prov, msg_prov = resolve_provider(cfg, args.provider)
    print(msg_prov)
    if not provider:
        sys.exit(1)

    ok_prov, prov_msgs = check_provider_block(provider, prov)
    for m in prov_msgs: print(m)
    if not ok_prov:
        sys.exit(1)

    ok_pol, pol_msgs = check_policies(cfg)
    for m in pol_msgs: print(m)

    env_var = prov.get("env_api_key") or prov.get("api_key_env") or ""
    if not env_var:
        print(f"{WARN} providers.{provider}.env_api_key/api_key_env not declared; client may not find your key.")
    else:
        ok_env, msg_env = check_env_key(env_var)
        print(msg_env)
        if not ok_env:
            # non-fatal but strongly recommended
            pass

    print(f"\n{OK} llm_config.json validation finished.")
    sys.exit(0)

if __name__ == "__main__":
    main()
