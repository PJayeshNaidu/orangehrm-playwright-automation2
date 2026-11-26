"""
project_config.py
=================
Shared helper to resolve the default project name from
``config/runtime_config.json → project.name``.

Every CLI script that accepts ``--project`` can call
:func:`resolve_project` to implement the pattern:

    CLI value  →  override
    No CLI value  →  read from runtime_config.json
    Neither  →  error out
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
RUNTIME_CONFIG = REPO_ROOT / "config" / "runtime_config.json"


def load_project_from_config() -> Optional[str]:
    """Return ``project.name`` from *runtime_config.json*, or *None*."""
    if RUNTIME_CONFIG.exists():
        try:
            with open(RUNTIME_CONFIG, encoding="utf-8") as fh:
                cfg = json.load(fh)
            return cfg.get("project", {}).get("name")
        except (json.JSONDecodeError, KeyError):
            pass
    return None


def resolve_project(cli_value: Optional[str]) -> str:
    """
    Return the project name to use.

    Priority:
        1. *cli_value* (explicit ``--project`` on the command line)
        2. ``project.name`` in *config/runtime_config.json*
        3. Exit with an error message
    """
    project = cli_value or load_project_from_config()
    if not project:
        print(
            "Error: could not determine project name.\n"
            "  Pass --project on the command line, or set\n"
            "  project.name in config/runtime_config.json."
        )
        sys.exit(1)
    return project
