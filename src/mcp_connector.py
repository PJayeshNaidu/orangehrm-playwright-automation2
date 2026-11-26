"""
mcp_connector.py

A minimal, real MCP connector that calls an HTTP endpoint exposed by an MCP server
(or any automation service) to navigate the application from UC/US and returns a
normalized list of navigation actions compatible with log_to_locator().

Expected server contract (default):
POST {base_url}{endpoint}
Body (JSON): {
  "usecase": "<markdown>",
  "userstory": "<markdown>",
  "start_url": "https://app.example.com",
  "options": { ... }
}
Response (200 JSON): {
  "actions": [
    {"page":"LoginPage","action":"fill","alias":"txt_Username","selector":"#username","type":"TextBox"},
    ...
  ]
}

Notes:
- The connector is intentionally liberal in normalization and accepts alternative keys
  like "events"/"steps" for the array and maps common fields.
- Add an API key via the api_key parameter to send Authorization: Bearer <key>.
- Runtime config: config/runtime_config.json (for tunable parameters like timeout)
"""
from __future__ import annotations
from typing import List, Dict, Any, Optional
from pathlib import Path
import requests

# Import runtime configuration
try:
    from .runtime_config import get_mcp_default_timeout
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False


class MCPConnector:
    def __init__(
        self,
        base_url: str,
        endpoint: str = "/mcp/navigate",
        api_key: Optional[str] = None,
        timeout: int = None,
        inspect_endpoint: str = "/mcp/inspect",
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.endpoint = endpoint if endpoint.startswith("/") else "/" + endpoint
        self.inspect_endpoint = inspect_endpoint if inspect_endpoint.startswith("/") else "/" + inspect_endpoint
        self.api_key = api_key
        
        # Get timeout from runtime config if not specified
        if timeout is None:
            if _HAS_RUNTIME_CONFIG:
                self.timeout = get_mcp_default_timeout()
            else:
                self.timeout = 60
        else:
            self.timeout = timeout
        
        self._session = requests.Session()

    def navigate(
        self,
        usecase_text: str,
        userstory_text: str,
        start_url: Optional[str] = None,
        options: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        url = f"{self.base_url}{self.endpoint}"
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        payload: Dict[str, Any] = {
            "usecase": usecase_text or "",
            "userstory": userstory_text or "",
            "start_url": start_url,
            "options": options or {},
        }
        resp = self._session.post(url, json=payload, headers=headers, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json()
        actions_raw = data.get("actions") or data.get("events") or data.get("steps") or []
        if not isinstance(actions_raw, list):
            raise ValueError("MCP server response must contain an array under 'actions'/'events'/'steps'")
        return [self._normalize_action(a) for a in actions_raw if isinstance(a, dict)]

    def _normalize_action(self, a: Dict[str, Any]) -> Dict[str, Any]:
        # Pass through known fields; map common alternates.
        action = a.get("action") or a.get("event") or a.get("type") or ""
        selector = a.get("selector") or a.get("locator") or ""
        alias = a.get("alias") or a.get("name")
        page = a.get("page") or a.get("pageName") or a.get("screen")
        ctrl_type = a.get("type") or a.get("controlType") or self._infer_control_type(action)
        out: Dict[str, Any] = {
            "page": page,
            "action": action,
            "alias": alias,
            "selector": selector,
            "type": ctrl_type,
        }
        # Forward common extras if present
        for k in ("value", "timestamp", "url"):
            if k in a:
                out[k] = a[k]
        return out

    def _infer_control_type(self, action: str) -> str:
        amap = {
            "fill": "TextBox",
            "type": "TextBox",
            "press": "TextBox",
            "click": "Button",
            "selectOption": "Dropdown",
            "select": "Dropdown",
            "check": "Checkbox",
            "uncheck": "Checkbox",
            "select_radio": "Radio",
            "goto": "Navigation",
            "hover": "Hover",
        }
        return amap.get(action, "Control")

    def inspect_control(
        self,
        page_name: str,
        control_alias: str,
        start_url: Optional[str] = None,
        existing: Optional[Dict[str, Any]] = None,
        options: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Ask MCP server to open a page and inspect a single control.

        Returns a normalized control info dict with keys like:
        {
          "locator": "#username",
          "controlType": "TextBox",
          "dataType": "string|number|email|password|date|...",
          "required": true/false,
          "default": "...",
          "options": ["A","B"],
        }
        """
        url = f"{self.base_url}{self.inspect_endpoint}"
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        payload: Dict[str, Any] = {
            "page": page_name,
            "alias": control_alias,
            "start_url": start_url,
            "existing": existing or {},
            "options": options or {},
        }
        resp = self._session.post(url, json=payload, headers=headers, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json() or {}
        # Normalize common fields
        out: Dict[str, Any] = {
            "locator": data.get("locator") or data.get("selector") or "",
            "controlType": data.get("controlType") or data.get("type") or "Control",
            "dataType": data.get("dataType") or data.get("datatype"),
            "required": data.get("required"),
            "default": data.get("default") or data.get("value"),
            "options": data.get("options") or data.get("values") or [],
        }
        # Pass through any additional keys from MCP response so downstream
        # tools (e.g., mcp_to_json) can consume richer metadata such as:
        # - disabled/hidden, primary action hints
        # - page title / breadcrumb / tabs / sections
        # - pageTransitions / conditional branching, error samples, etc.
        for k, v in data.items():
            if k not in out:
                out[k] = v
        return out


