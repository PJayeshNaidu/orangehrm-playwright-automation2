# Editable overrides

Files in this folder let you customize behavior on a client machine **without rebuilding** the
packaged application.

## `llm_client.py` — the LLM client implementation

`overrides/llm_client.py` is a full, editable copy of the packaged LLM client. The application loads
it at startup and uses it in place of the built-in default.

- **Edit** the `LLMClient` class in this file to change LLM behavior — request/response handling,
  provider integration, prompt shaping, retries, etc. Changes take effect the next time you run the
  app; **no rebuild is required**.
- The file **must** define a class named `LLMClient`.
- Leave the imports as-is. Relative imports such as `from .runtime_config import ...` and
  `from .llm_telemetry import ...`, and third-party imports (`requests`, `dotenv`), resolve to the
  modules bundled inside the package.
- **Revert:** delete or rename this file to fall back to the built-in default.
- **Safety net:** if this file has a syntax or import error, the app logs a warning and falls back to
  the built-in default so it keeps running. If your edits don't seem to take effect, check the
  console / log for a message starting with `External llm_client override failed to load`.

## Advanced

Set the environment variable `QE_LLM_CLIENT_PATH` to load the implementation from a specific `.py`
file path instead of this folder.
