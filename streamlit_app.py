"""
Streamlit Chatbot App (mss-qe-chatbot/streamlit_app.py)

- Uses config/llm_config.json and .env to connect to the LLM via src/llm_client.LLMClient
- Prompt input + file uploads, markdown output with copy and scroll
- Chat history with search; memory/context across sessions (persisted in logs/)

Run:
  streamlit run mss-qe-chatbot/streamlit_app.py

Requirements (install in your environment):
  pip install -r mss-qe-chatbot/requirements.txt
"""
from __future__ import annotations
import os
import sys
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any
import argparse

import logging
import time


import streamlit as st
from dotenv import load_dotenv

import sqlite3
import streamlit.components.v1 as components

# Ensure repository root is on sys.path even when running from this subfolder
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
print(f"Using ROOT_DIR={ROOT_DIR} for imports")
from src.llm_client import LLMClient  # noqa: E402
from src.llm_telemetry import (
    start_run as llm_start_run,
    log_individual_prompt as llm_log_prompt,
    update_run_with_prompt as llm_update_run,
)  # noqa: E402

# Import runtime configuration
try:
    from src.runtime_config import (
        get_streamlit_chat_temperature,
        get_streamlit_kb_config,
    )
    _HAS_RUNTIME_CONFIG = True
except ImportError:
    _HAS_RUNTIME_CONFIG = False

APP_TITLE = "MSS QE Chatbot"
STORE_PATH = ROOT_DIR / "logs/chat_store.json"
DB_PATH = ROOT_DIR / "logs/chat_store.db"

UPLOADS_DIR = ROOT_DIR / "logs/uploads"
def _resolve_llm_config_path(default_path: Path) -> Path:
    """Resolve LLM config path with precedence: CLI --llm > env > default.
    Usage to pass via CLI: streamlit run mss-qe-chatbot/streamlit_app.py -- --llm config/llm_config.json
    """
    # CLI override (args after "--" are forwarded by Streamlit)
    try:
        parser = argparse.ArgumentParser(add_help=False)
        parser.add_argument("--llm", dest="llm", default=None)
        args, _ = parser.parse_known_args()
        if args.llm:
            p = Path(args.llm)
            return p if p.is_absolute() else (ROOT_DIR / p)
    except Exception:
        pass
    # Env var override
    env_llm = os.environ.get("LLM_CONFIG") or os.environ.get("LLM_CONFIG_PATH")
    if env_llm:
        p = Path(env_llm)
        return p if p.is_absolute() else (ROOT_DIR / p)
    return default_path

LLM_CONFIG_PATH = _resolve_llm_config_path(ROOT_DIR / "config/llm_config.json")
KB_DIR = ROOT_DIR / "logs/kb"
def _resolve_llm_provider_override() -> str | None:
    """Resolve a provider override from CLI or environment.
    If --llm looks like a path (has slashes, .json, or exists), treat it as a path (no provider override).
    Otherwise, return the value as provider name.
    """
    # CLI
    try:
        parser = argparse.ArgumentParser(add_help=False)
        parser.add_argument("--llm", dest="llm", default=None)
        args, _ = parser.parse_known_args()
        v = (args.llm or "").strip()
        if v:
            if any(sep in v for sep in ("/", "\\")) or v.lower().endswith(".json") or Path(v).exists():
                return None
            return v  # provider name
    except Exception:
        pass
    # ENV
    env_v = os.environ.get("LLM_PROVIDER")
    return env_v.strip() if env_v else None
# ----- Logging setup -----
LOGGER = logging.getLogger("mss_qe_chatbot")

def _setup_logging() -> None:
    if not LOGGER.handlers:
        handler = logging.StreamHandler(stream=sys.stdout)
        formatter = logging.Formatter("%(asctime)s %(levelname)s [%(name)s] %(message)s")
        handler.setFormatter(formatter)
        LOGGER.addHandler(handler)
    level_str = (os.environ.get("MSS_QE_CHATBOT_LOG_LEVEL") or "INFO").upper()
    level = getattr(logging, level_str, logging.INFO)
    LOGGER.setLevel(level)
    LOGGER.propagate = False


LLM_PROVIDER_OVERRIDE = _resolve_llm_provider_override()

_setup_logging()
LOGGER.info(f"LLM_CONFIG_PATH: {LLM_CONFIG_PATH}")
LOGGER.info(f"LLM_PROVIDER_OVERRIDE: {LLM_PROVIDER_OVERRIDE or '(none)'}")


DOTENV_PATH = ROOT_DIR / ".env"

# --------------- Database (SQLite) ---------------

def db_conn():
    con = sqlite3.connect(DB_PATH, check_same_thread=False)
    con.row_factory = sqlite3.Row
    return con


def db_init():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with db_conn() as con:
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS sessions (
                id TEXT PRIMARY KEY,
                title TEXT,
                created_at TEXT,
                memory TEXT
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id TEXT PRIMARY KEY,
                session_id TEXT,
                role TEXT,
                content TEXT,
                ts TEXT,
                FOREIGN KEY(session_id) REFERENCES sessions(id) ON DELETE CASCADE
            )
            """
        )
        con.commit()
        # Try to enable FTS5 for fast search (safe no-op if unavailable)
        try:
            cur.execute("CREATE VIRTUAL TABLE IF NOT EXISTS messages_fts USING fts5(content, session_id, message_id, content='messages', content_rowid='rowid')")
            # Triggers to keep FTS index in sync
            cur.execute(
                """
                CREATE TRIGGER IF NOT EXISTS messages_ai AFTER INSERT ON messages BEGIN
                  INSERT INTO messages_fts(rowid, content, session_id, message_id)
                  VALUES (new.rowid, new.content, new.session_id, new.id);
                END;
                """
            )
            cur.execute(
                """
                CREATE TRIGGER IF NOT EXISTS messages_ad AFTER DELETE ON messages BEGIN
                  INSERT INTO messages_fts(messages_fts, rowid, content, session_id, message_id)
                  VALUES ('delete', old.rowid, old.content, old.session_id, old.id);
                END;
                """
            )
            cur.execute(
                """
                CREATE TRIGGER IF NOT EXISTS messages_au AFTER UPDATE ON messages BEGIN
                  INSERT INTO messages_fts(messages_fts, rowid, content, session_id, message_id)
                  VALUES ('delete', old.rowid, old.content, old.session_id, old.id);
                  INSERT INTO messages_fts(rowid, content, session_id, message_id)
                  VALUES (new.rowid, new.content, new.session_id, new.id);
                END;
                """
            )
            # Backfill FTS if empty but messages exist
            cnt_msgs = cur.execute("SELECT COUNT(1) FROM messages").fetchone()[0]
            cnt_fts = 0
            try:
                cnt_fts = cur.execute("SELECT COUNT(1) FROM messages_fts").fetchone()[0]
            except Exception:
                cnt_fts = 0
            if cnt_msgs and not cnt_fts:
                cur.execute("INSERT INTO messages_fts(rowid, content, session_id, message_id) SELECT rowid, content, session_id, id FROM messages")
            con.commit()
        except Exception:
            # FTS not available; continue with LIKE-based search
            pass

        # App settings table (simple key/value)
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
            """
        )

        # Knowledge base collections table
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS kb_collections (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                description TEXT,
                created_at TEXT
            )
            """
        )

        # Knowledge base files table
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS kb_files (
                id TEXT PRIMARY KEY,
                collection_id TEXT,
                filename TEXT,
                mime TEXT,
                size INTEGER,
                uploaded_at TEXT,
                text_content TEXT,
                FOREIGN KEY(collection_id) REFERENCES kb_collections(id) ON DELETE CASCADE
            )
            """
        )
        con.commit()

        # Migrate existing data: add collection_id column if it doesn't exist
        try:
            # Check if collection_id column exists
            columns = [row[1] for row in cur.execute("PRAGMA table_info(kb_files)").fetchall()]
            if 'collection_id' not in columns:
                LOGGER.info("Migrating kb_files table to add collection_id column")
                # Create default collection
                default_id = str(uuid.uuid4())
                cur.execute(
                    "INSERT OR IGNORE INTO kb_collections(id, name, description, created_at) VALUES(?,?,?,?)",
                    (default_id, "Default", "Default knowledge base", _now_iso())
                )
                # Add column (SQLite doesn't support adding FK constraints to existing tables)
                cur.execute("ALTER TABLE kb_files ADD COLUMN collection_id TEXT")
                # Update existing files to use default collection
                cur.execute("UPDATE kb_files SET collection_id = ? WHERE collection_id IS NULL", (default_id,))
                con.commit()
                LOGGER.info("Migration complete: added collection_id to kb_files")
        except Exception as e:
            LOGGER.warning(f"Migration check/execution failed (may be normal): {e}")

        # Ensure default collection exists
        try:
            count = cur.execute("SELECT COUNT(*) FROM kb_collections WHERE name='Default'").fetchone()[0]
            if count == 0:
                default_id = str(uuid.uuid4())
                cur.execute(
                    "INSERT INTO kb_collections(id, name, description, created_at) VALUES(?,?,?,?)",
                    (default_id, "Default", "Default knowledge base", _now_iso())
                )
                con.commit()
                LOGGER.info("Created default KB collection")
        except Exception as e:
            LOGGER.warning(f"Failed to ensure default collection: {e}")

        # Try to enable FTS5 for knowledge base
        try:
            cur.execute("CREATE VIRTUAL TABLE IF NOT EXISTS kb_fts USING fts5(text_content, filename, file_id, content='kb_files', content_rowid='rowid')")
            cur.execute(
                """
                CREATE TRIGGER IF NOT EXISTS kb_ai AFTER INSERT ON kb_files BEGIN
                  INSERT INTO kb_fts(rowid, text_content, filename, file_id)
                  VALUES (new.rowid, new.text_content, new.filename, new.id);
                END;
                """
            )
            cur.execute(
                """
                CREATE TRIGGER IF NOT EXISTS kb_ad AFTER DELETE ON kb_files BEGIN
                  INSERT INTO kb_fts(kb_fts, rowid, text_content, filename, file_id)
                  VALUES ('delete', old.rowid, old.text_content, old.filename, old.id);
                END;
                """
            )
            cur.execute(
                """
                CREATE TRIGGER IF NOT EXISTS kb_au AFTER UPDATE ON kb_files BEGIN
                  INSERT INTO kb_fts(kb_fts, rowid, text_content, filename, file_id)
                  VALUES ('delete', old.rowid, old.text_content, old.filename, old.id);
                  INSERT INTO kb_fts(rowid, text_content, filename, file_id)
                  VALUES (new.rowid, new.text_content, new.filename, new.id);
                END;
                """
            )
            # Backfill FTS if empty
            kb_cnt = cur.execute("SELECT COUNT(1) FROM kb_files").fetchone()[0]
            kb_fts_cnt = 0
            try:
                kb_fts_cnt = cur.execute("SELECT COUNT(1) FROM kb_fts").fetchone()[0]
            except Exception:
                kb_fts_cnt = 0
            if kb_cnt and not kb_fts_cnt:
                cur.execute("INSERT INTO kb_fts(rowid, text_content, filename, file_id) SELECT rowid, text_content, filename, id FROM kb_files")
            con.commit()
        except Exception:
            pass

            # FTS not available; continue with LIKE-based search
            pass


        # Optional one-time migration from JSON store if DB is empty
        try:
            count = cur.execute("SELECT COUNT(1) FROM sessions").fetchone()[0]
        except Exception:
            count = 0
        if count == 0 and STORE_PATH.exists():
            try:
                data = json.loads(STORE_PATH.read_text(encoding="utf-8"))
                sessions = data.get("sessions", {})
                for sid, sess in sessions.items():
                    cur.execute(
                        "INSERT OR IGNORE INTO sessions(id, title, created_at, memory) VALUES(?,?,?,?)",
                        (
                            sid,
                            sess.get("title", "New Chat"),
                            sess.get("created_at", _now_iso()),
                            sess.get("memory", ""),
                        ),
                    )
                    for m in sess.get("messages", []):
                        cur.execute(
                            "INSERT OR IGNORE INTO messages(id, session_id, role, content, ts) VALUES(?,?,?,?,?)",
                            (str(uuid.uuid4()), sid, m.get("role", "user"), m.get("content", ""), m.get("ts", _now_iso())),
                        )
                con.commit()
            except Exception:
                pass



# ----- Settings helpers -----

def db_get_setting(key: str, default: str | None = None) -> str | None:
    with db_conn() as con:
        row = con.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return (row["value"] if row else default)


def db_set_setting(key: str, value: str) -> None:
    with db_conn() as con:
        con.execute(
            "INSERT INTO settings(key, value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (key, value),
        )
        con.commit()


def get_setting_bool(key: str, default: bool = False) -> bool:
    val = db_get_setting(key)
    if val is None:
        return default
    return str(val).strip().lower() in ("1", "true", "yes", "on")




def get_setting_int(key: str, default: int = 0) -> int:
    """Read an integer from settings with a safe fallback."""
    val = db_get_setting(key)
    if val is None:
        return default
    try:
        return int(val)
    except Exception:
        try:
            return int(str(val).strip())
        except Exception:
            return default

# ----- Knowledge base helpers -----

# KB Collections
def db_kb_list_collections() -> List[Dict[str, Any]]:
    """List all KB collections"""
    with db_conn() as con:
        con.row_factory = sqlite3.Row
        rows = con.execute(
            "SELECT id, name, description, created_at FROM kb_collections ORDER BY name"
        ).fetchall()
        return [dict(r) for r in rows]


def db_kb_create_collection(name: str, description: str = "") -> str:
    """Create a new KB collection"""
    cid = str(uuid.uuid4())
    with db_conn() as con:
        con.execute(
            "INSERT INTO kb_collections(id, name, description, created_at) VALUES(?,?,?,?)",
            (cid, name, description, _now_iso())
        )
        con.commit()
    LOGGER.info(f"Created KB collection: {name} (id={cid})")
    return cid


def db_kb_rename_collection(collection_id: str, new_name: str) -> None:
    """Rename a KB collection"""
    with db_conn() as con:
        con.execute(
            "UPDATE kb_collections SET name=? WHERE id=?",
            (new_name, collection_id)
        )
        con.commit()
    LOGGER.info(f"Renamed KB collection {collection_id} to {new_name}")


def db_kb_delete_collection(collection_id: str) -> None:
    """Delete a KB collection and all its files"""
    with db_conn() as con:
        # Get collection name for logging
        name = con.execute("SELECT name FROM kb_collections WHERE id=?", (collection_id,)).fetchone()
        name = name[0] if name else "Unknown"

        # Delete collection (CASCADE will delete files)
        con.execute("DELETE FROM kb_collections WHERE id=?", (collection_id,))
        con.commit()
    LOGGER.info(f"Deleted KB collection: {name} (id={collection_id})")


def db_kb_get_default_collection() -> str:
    """Get or create the default collection ID"""
    with db_conn() as con:
        row = con.execute("SELECT id FROM kb_collections WHERE name='Default'").fetchone()
        if row:
            return row[0]
        # Create default if it doesn't exist
        cid = str(uuid.uuid4())
        con.execute(
            "INSERT INTO kb_collections(id, name, description, created_at) VALUES(?,?,?,?)",
            (cid, "Default", "Default knowledge base", _now_iso())
        )
        con.commit()
        return cid


# KB Files
def db_kb_add(filename: str, mime: str, size: int, text_content: str, collection_id: str = None) -> str:
    """Add a file to a KB collection"""
    if collection_id is None:
        collection_id = db_kb_get_default_collection()

    fid = str(uuid.uuid4())
    with db_conn() as con:
        con.execute(
            "INSERT INTO kb_files(id, collection_id, filename, mime, size, uploaded_at, text_content) VALUES(?,?,?,?,?,?,?)",
            (fid, collection_id, filename, mime, size, _now_iso(), text_content),
        )
        con.commit()
    return fid


def db_kb_count(collection_id: str = None) -> int:
    """Count files in a KB collection (or all if collection_id is None)"""
    with db_conn() as con:
        if collection_id:
            return con.execute("SELECT COUNT(1) FROM kb_files WHERE collection_id=?", (collection_id,)).fetchone()[0]
        else:
            return con.execute("SELECT COUNT(1) FROM kb_files").fetchone()[0]


def db_kb_list_files(collection_id: str) -> List[Dict[str, Any]]:
    """List all files in a KB collection"""
    with db_conn() as con:
        con.row_factory = sqlite3.Row
        rows = con.execute(
            "SELECT id, filename, mime, size, uploaded_at, LENGTH(text_content) as text_length FROM kb_files WHERE collection_id=? ORDER BY uploaded_at DESC",
            (collection_id,)
        ).fetchall()
        return [dict(r) for r in rows]


def db_kb_delete_file(file_id: str) -> None:
    """Delete a single file from KB"""
    with db_conn() as con:
        con.execute("DELETE FROM kb_files WHERE id=?", (file_id,))
        con.commit()


def db_kb_clear(collection_id: str = None) -> None:
    """Clear all files in a KB collection (or all if collection_id is None)"""
    with db_conn() as con:
        if collection_id:
            con.execute("DELETE FROM kb_files WHERE collection_id=?", (collection_id,))
        else:
            con.execute("DELETE FROM kb_files")
        con.commit()


def _extract_relevant_excerpt(text: str, query: str, max_chars: int = 1200) -> str:
    """
    Extract the most relevant section of text based on query keywords.
    Finds the section with the highest density of keyword matches.
    Falls back to beginning of document if no matches found.
    """
    if len(text) <= max_chars:
        return text

    # Extract query keywords (ignore short words and common words)
    stop_words = {'how', 'can', 'the', 'what', 'when', 'where', 'why', 'who', 'which', 'this', 'that', 'these', 'those'}
    keywords = [w.lower() for w in query.split() if len(w) > 2 and w.lower() not in stop_words]
    if not keywords:
        return text[:max_chars]

    # Find all positions where keywords appear
    text_lower = text.lower()
    all_positions = []
    for keyword in keywords:
        pos = 0
        while True:
            pos = text_lower.find(keyword, pos)
            if pos == -1:
                break
            all_positions.append(pos)
            pos += 1

    if not all_positions:
        # No keywords found, return beginning
        return text[:max_chars]

    # Find the position with the highest density of keywords
    # by checking which position has the most keywords within max_chars window
    best_pos = all_positions[0]
    best_score = 0

    for pos in all_positions:
        # Count how many keyword positions fall within a window starting at this position
        score = sum(1 for p in all_positions if pos <= p < pos + max_chars)
        if score > best_score:
            best_score = score
            best_pos = pos

    # Try to start at a paragraph or section boundary before the best position
    # Look back up to 500 chars for a good break point
    search_start = max(0, best_pos - 500)
    chunk_before = text[search_start:best_pos]

    # Look for section headers (##) or paragraph breaks (\n\n)
    section_break = chunk_before.rfind('\n## ')
    para_break = chunk_before.rfind('\n\n')

    if section_break != -1:
        start_pos = search_start + section_break + 1
    elif para_break != -1:
        start_pos = search_start + para_break + 2
    else:
        # Start a bit before the keyword
        start_pos = max(0, best_pos - 200)

    # Extract the excerpt
    excerpt = text[start_pos:start_pos + max_chars]

    # Add ellipsis if truncated
    if start_pos > 0:
        excerpt = "...\n" + excerpt
    if start_pos + max_chars < len(text):
        excerpt = excerpt + "\n..."

    LOGGER.debug(f"KB excerpt: extracted from pos {start_pos}, best keyword density at {best_pos} (score={best_score}), length {len(excerpt)}")
    return excerpt


def db_kb_search(q: str, limit: int = 5, collection_id: str = None) -> List[Dict[str, Any]]:
    """Search KB files, optionally filtered by collection"""
    like = f"%{q}%"
    with db_conn() as con:
        # Prefer FTS if available
        try:
            has_fts = con.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='kb_fts'"
            ).fetchone() is not None
        except Exception:
            has_fts = False

        if has_fts:
            try:
                # Sanitize query for FTS5: escape special chars and use OR for multi-word queries
                # FTS5 special chars: " ( ) AND OR NOT
                fts_query = q.replace('"', '""')  # Escape quotes
                # For simple multi-word queries, join with OR
                words = fts_query.split()
                if len(words) > 1:
                    fts_query = " OR ".join(f'"{w}"' for w in words if w.strip())
                elif words:
                    fts_query = f'"{words[0]}"'

                LOGGER.debug(f"KB FTS search: original='{q}' fts_query='{fts_query}' collection={collection_id}")

                if collection_id:
                    rows = con.execute(
                        "SELECT k.id, k.filename, k.text_content FROM kb_files k JOIN kb_fts f ON k.rowid=f.rowid "
                        "WHERE kb_fts MATCH ? AND k.collection_id=? LIMIT ?",
                        (fts_query, collection_id, limit),
                    ).fetchall()
                else:
                    rows = con.execute(
                        "SELECT k.id, k.filename, k.text_content FROM kb_files k JOIN kb_fts f ON k.rowid=f.rowid "
                        "WHERE kb_fts MATCH ? LIMIT ?",
                        (fts_query, limit),
                    ).fetchall()
                LOGGER.debug(f"KB FTS search returned {len(rows)} results")
            except Exception as e:
                LOGGER.warning(f"KB FTS search failed: {e}, falling back to LIKE")
                if collection_id:
                    rows = con.execute(
                        "SELECT id, filename, text_content FROM kb_files WHERE (filename LIKE ? OR text_content LIKE ?) AND collection_id=? LIMIT ?",
                        (like, like, collection_id, limit),
                    ).fetchall()
                else:
                    rows = con.execute(
                        "SELECT id, filename, text_content FROM kb_files WHERE filename LIKE ? OR text_content LIKE ? LIMIT ?",
                        (like, like, limit),
                    ).fetchall()
        else:
            LOGGER.debug(f"KB LIKE search: query='{q}' collection={collection_id}")
            if collection_id:
                rows = con.execute(
                    "SELECT id, filename, text_content FROM kb_files WHERE (filename LIKE ? OR text_content LIKE ?) AND collection_id=? LIMIT ?",
                    (like, like, collection_id, limit),
                ).fetchall()
            else:
                rows = con.execute(
                    "SELECT id, filename, text_content FROM kb_files WHERE filename LIKE ? OR text_content LIKE ? LIMIT ?",
                    (like, like, limit),
                ).fetchall()
            LOGGER.debug(f"KB LIKE search returned {len(rows)} results")
        return [dict(r) for r in rows]

def db_new_session(title: str | None = None) -> str:
    sid = str(uuid.uuid4())
    with db_conn() as con:
        con.execute(
            "INSERT INTO sessions(id, title, created_at, memory) VALUES(?,?,?,?)",
            (sid, title or "New Chat", _now_iso(), ""),
        )
        con.commit()
    return sid


def db_update_title(sid: str, title: str) -> None:
    with db_conn() as con:
        con.execute("UPDATE sessions SET title=? WHERE id=?", (title, sid))
        con.commit()


def db_delete_session(sid: str) -> None:
    with db_conn() as con:
        con.execute("DELETE FROM messages WHERE session_id=?", (sid,))
        con.execute("DELETE FROM sessions WHERE id=?", (sid,))
        con.commit()


def db_append_memory(sid: str, note: str) -> None:
    with db_conn() as con:
        row = con.execute("SELECT memory FROM sessions WHERE id=?", (sid,)).fetchone()
        prev = row["memory"] if row and row["memory"] else ""
        new_val = (prev + "\n\n" + note).strip() if prev else note
        con.execute("UPDATE sessions SET memory=? WHERE id=?", (new_val, sid))
        con.commit()


def db_get_session(sid: str) -> Dict[str, Any] | None:
    with db_conn() as con:
        srow = con.execute("SELECT * FROM sessions WHERE id=?", (sid,)).fetchone()
        if not srow:
            return None
        msgs = [dict(r) for r in con.execute(
            "SELECT role, content, ts FROM messages WHERE session_id=? ORDER BY ts ASC", (sid,)
        ).fetchall()]
        return {
            "id": srow["id"],
            "title": srow["title"],
            "created_at": srow["created_at"],
            "memory": srow["memory"] or "",
            "messages": msgs,
        }

# --------------- Settings UI ---------------

def render_settings():
    st.sidebar.title("Settings")

    # LLM provider selection (from llm_config.json)
    st.sidebar.subheader("LLM")
    providers: List[str] = []
    _cfg = {}
    try:
        _cfg = json.loads(Path(LLM_CONFIG_PATH).read_text(encoding="utf-8"))
        providers = list((_cfg.get("providers") or {}).keys())
    except Exception:
        providers = []
    if providers:
        saved = db_get_setting("llm_provider")
        default_idx = 0
        # Prefer saved selection; else CLI override; else file default; else first
        if saved in providers:
            default_idx = providers.index(saved)
        elif LLM_PROVIDER_OVERRIDE in providers:
            default_idx = providers.index(LLM_PROVIDER_OVERRIDE)
        else:
            file_default = _cfg.get("provider") if isinstance(_cfg, dict) else None
            if file_default in providers:
                default_idx = providers.index(file_default)
        chosen = st.sidebar.selectbox(
            "Provider",
            providers,
            index=default_idx,
            help="Pick which provider block from llm_config.json to use",
        )
        if chosen != (saved or ""):
            LOGGER.info("Settings: provider changed %s -> %s", saved, chosen)
            db_set_setting("llm_provider", chosen)
            st.session_state["active_llm_provider"] = chosen
            # Reset client to force re-init with new provider
            if "llm_client" in st.session_state:
                del st.session_state["llm_client"]
            st.rerun()
    else:
        st.sidebar.warning("No providers found in llm_config.json")
    st.sidebar.caption(f"Config: {LLM_CONFIG_PATH}")

    # Toggles
    kb_enabled = st.sidebar.checkbox(
        "Use knowledge base in answers",

        value=get_setting_bool("kb_enabled", True),
        help="When enabled, the assistant retrieves relevant snippets from your uploaded documents and includes them in context.",
    )
    db_set_setting("kb_enabled", "true" if kb_enabled else "false")

    use_local_only = st.sidebar.checkbox(
        "Use local content only (no external web)",
        value=get_setting_bool("use_local_only", False),
        help="If enabled, the assistant will answer only from the Knowledge Base and chat history. If insufficient, it will say it doesn't know.",
    )
    db_set_setting("use_local_only", "true" if use_local_only else "false")

    # Retrieval limits (to include more docs per answer)
    max_docs = st.sidebar.slider(
        "KB excerpts to include in answers",
        min_value=1,
        max_value=50,
        value=get_setting_int("kb_max_docs", 5),
        help="How many matching documents/snippets to include in the LLM context. Larger numbers use more tokens.",
    )
    db_set_setting("kb_max_docs", str(max_docs))

    max_chars = st.sidebar.slider(
        "Max characters per excerpt",
        min_value=200,
        max_value=5000,
        step=50,
        value=get_setting_int("kb_max_chars", 1200),
        help="Each selected document is truncated to this length before adding to context.",
    )
    db_set_setting("kb_max_chars", str(max_chars))

    st.sidebar.markdown("---")
    st.sidebar.subheader("📚 Knowledge Base")

    # KB Collection Management
    collections = db_kb_list_collections()
    if not collections:
        # Create default collection if none exist
        db_kb_create_collection("Default", "Default knowledge base")
        collections = db_kb_list_collections()

    # Get or set active collection
    if "active_kb_collection" not in st.session_state:
        st.session_state["active_kb_collection"] = collections[0]["id"]

    active_collection_id = st.session_state["active_kb_collection"]
    active_collection = next((c for c in collections if c["id"] == active_collection_id), collections[0])

    # Collection selector
    collection_names = [c["name"] for c in collections]
    current_idx = next((i for i, c in enumerate(collections) if c["id"] == active_collection_id), 0)

    selected_name = st.sidebar.selectbox(
        "Active Collection",
        collection_names,
        index=current_idx,
        key="kb_collection_selector"
    )

    # Update active collection if changed
    selected_collection = next(c for c in collections if c["name"] == selected_name)
    if selected_collection["id"] != active_collection_id:
        st.session_state["active_kb_collection"] = selected_collection["id"]
        st.rerun()

    active_collection_id = selected_collection["id"]
    doc_count = db_kb_count(active_collection_id)
    st.sidebar.caption(f"📄 {doc_count} document(s) in this collection")

    # Collection management buttons
    col1, col2, col3 = st.sidebar.columns(3)

    # New collection
    if col1.button("➕", help="New collection"):
        st.session_state["show_new_kb"] = True

    # Rename collection
    if col2.button("✏️", help="Rename collection"):
        st.session_state["show_rename_kb"] = True

    # Delete collection
    if col3.button("🗑️", help="Delete collection"):
        if len(collections) > 1:
            st.session_state["show_delete_kb"] = True
        else:
            st.sidebar.error("Cannot delete the last collection")

    # New collection dialog
    if st.session_state.get("show_new_kb"):
        with st.sidebar.form("new_kb_form"):
            new_name = st.text_input("Collection name")
            new_desc = st.text_area("Description (optional)")
            col_a, col_b = st.columns(2)
            if col_a.form_submit_button("Create"):
                if new_name:
                    try:
                        new_id = db_kb_create_collection(new_name, new_desc)
                        st.session_state["active_kb_collection"] = new_id
                        st.session_state["show_new_kb"] = False
                        st.success(f"Created collection: {new_name}")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Failed to create collection: {e}")
                else:
                    st.error("Please enter a name")
            if col_b.form_submit_button("Cancel"):
                st.session_state["show_new_kb"] = False
                st.rerun()

    # Rename collection dialog
    if st.session_state.get("show_rename_kb"):
        with st.sidebar.form("rename_kb_form"):
            rename_val = st.text_input("New name", value=selected_collection["name"])
            col_a, col_b = st.columns(2)
            if col_a.form_submit_button("Rename"):
                if rename_val and rename_val != selected_collection["name"]:
                    try:
                        db_kb_rename_collection(active_collection_id, rename_val)
                        st.session_state["show_rename_kb"] = False
                        st.success(f"Renamed to: {rename_val}")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Failed to rename: {e}")
            if col_b.form_submit_button("Cancel"):
                st.session_state["show_rename_kb"] = False
                st.rerun()

    # Delete collection dialog
    if st.session_state.get("show_delete_kb"):
        st.sidebar.error(f"Delete '{selected_collection['name']}'? This will remove all documents in it.")
        col_a, col_b = st.sidebar.columns(2)
        if col_a.button("Confirm Delete", key="kb_delete_confirm"):
            try:
                db_kb_delete_collection(active_collection_id)
                # Switch to first remaining collection
                remaining = db_kb_list_collections()
                st.session_state["active_kb_collection"] = remaining[0]["id"] if remaining else None
                st.session_state["show_delete_kb"] = False
                st.success("Collection deleted")
                st.rerun()
            except Exception as e:
                st.error(f"Failed to delete: {e}")
        if col_b.button("Cancel", key="kb_delete_cancel"):
            st.session_state["show_delete_kb"] = False
            st.rerun()

    # Add documents to collection
    st.sidebar.markdown("---")
    with st.sidebar.expander("➕ Add Documents", expanded=False):
        uploads = st.file_uploader(
            "Upload files",
            type=["md", "markdown", "txt", "json", "pdf", "xlsx", "xls", "docx", "pptx", "png", "jpg", "jpeg", "gif", "bmp"],
            accept_multiple_files=True,
            key="kb_uploads",
            help="Supported: Markdown, Text, JSON, PDF, Excel, Word, PowerPoint, Images"
        )
        if uploads and st.button("📥 Ingest to Collection"):
            # Use session state to ensure we have the correct collection ID
            coll_id = st.session_state.get("active_kb_collection", active_collection_id)
            LOGGER.info(f"KB: Starting ingestion of {len(uploads)} file(s) to collection {coll_id}")
            KB_DIR.mkdir(parents=True, exist_ok=True)
            added, warnings = 0, []
            for f in uploads:
                try:
                    LOGGER.info(f"KB: Processing file {f.name} (type={getattr(f, 'type', 'unknown')})")
                    raw = f.getbuffer()
                    text, warn = _extract_text_for_kb(f.name, raw, getattr(f, "type", None))
                    if warn:
                        LOGGER.warning(f"KB: Extraction warning for {f.name}: {warn}")
                        warnings.append(warn)
                    if not text.strip():
                        LOGGER.warning(f"KB: No text extracted from {f.name}")
                        warnings.append(f"No text extracted from {f.name}")
                        continue
                    # Save original to disk
                    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
                    dest = KB_DIR / f"{ts}_{safe_filename(f.name)}"
                    dest.write_bytes(raw)
                    # Store in DB with collection_id
                    file_id = db_kb_add(f.name, getattr(f, "type", ""), len(raw), text, coll_id)
                    LOGGER.info(f"KB: Added {f.name} to collection {coll_id[:8]}... (file_id={file_id[:8]}..., text_len={len(text)})")
                    added += 1
                except Exception as e:
                    LOGGER.error(f"KB: Failed to ingest {f.name}: {e}", exc_info=True)
                    warnings.append(f"Failed to ingest {f.name}: {e}")

            LOGGER.info(f"KB: Ingestion complete. Added {added}/{len(uploads)} files to collection {coll_id[:8]}...")
            st.success(f"✅ Ingested {added} document(s) into '{selected_collection['name']}'")
            if warnings:
                for w in warnings:
                    st.warning(w)
            st.rerun()

    # View documents in collection
    with st.sidebar.expander("📄 View Documents", expanded=False):
        files = db_kb_list_files(active_collection_id)
        if files:
            for f in files:
                col_a, col_b = st.columns([4, 1])
                with col_a:
                    st.write(f"**{f['filename']}**")
                    st.caption(f"{f['mime']} • {f['size']:,} bytes • {f['text_length']:,} chars")
                with col_b:
                    if st.button("🗑️", key=f"del_{f['id']}", help="Delete"):
                        db_kb_delete_file(f['id'])
                        st.rerun()
        else:
            st.info("No documents in this collection")

    # Clear collection
    st.sidebar.markdown("---")
    st.session_state.setdefault("confirm_clear_kb", False)
    if st.sidebar.button("🗑️ Clear Collection"):
        st.session_state["confirm_clear_kb"] = True
    if st.session_state.get("confirm_clear_kb"):
        st.sidebar.error(f"Remove all documents from '{selected_collection['name']}'?")
        c1, c2 = st.sidebar.columns(2)
        if c1.button("Confirm", key="kb_clear_yes"):
            db_kb_clear(active_collection_id)
            st.session_state["confirm_clear_kb"] = False
            st.success("Collection cleared")
            st.rerun()
        if c2.button("Cancel", key="kb_clear_no"):
            st.session_state["confirm_clear_kb"] = False
            st.rerun()

    # Quick KB search tester
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔍 Search Collection")
    q = st.sidebar.text_input("Query", key="kb_search_q")
    if q:
        # Use runtime config for search limit if available
        kb_cfg = get_streamlit_kb_config() if _HAS_RUNTIME_CONFIG else {}
        search_limit = kb_cfg.get("search_limit_sidebar", 8)
        results = db_kb_search(q, limit=search_limit, collection_id=active_collection_id)
        if results:
            st.sidebar.success(f"Found {len(results)} result(s)")
            for r in results:
                st.sidebar.write(f"• {r['filename']}")
                st.sidebar.caption(truncate(sanitize_text(r.get("text_content", "")), 200))
        else:
            st.sidebar.info("No results found")



def db_list_sessions() -> List[Dict[str, Any]]:
    with db_conn() as con:
        rows = con.execute("SELECT id, title, created_at FROM sessions ORDER BY created_at DESC").fetchall()
        return [dict(r) for r in rows]


def db_add_message(sid: str, role: str, content: str, ts: str | None = None) -> None:
    mid = str(uuid.uuid4())
    ts = ts or _now_iso()
    with db_conn() as con:
        con.execute(
            "INSERT INTO messages(id, session_id, role, content, ts) VALUES(?,?,?,?,?)",
            (mid, sid, role, content, ts),
        )
        con.commit()


def db_clear_messages(sid: str) -> None:
    with db_conn() as con:
        con.execute("DELETE FROM messages WHERE session_id=?", (sid,))
        con.commit()



def db_search_sessions(q: str) -> List[tuple[str, str, str]]:
    like = f"%{q}%"
    with db_conn() as con:
        # Prefer FTS if available; fallback to LIKE
        try:
            has_fts = con.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='messages_fts'"
            ).fetchone() is not None
        except Exception:
            has_fts = False

        results: List[tuple[str, str, str]] = []
        if has_fts:
            try:
                sess_rows = con.execute(
                    "SELECT DISTINCT s.id, s.title FROM sessions s LEFT JOIN messages_fts f ON s.id=f.session_id "
                    "WHERE s.title LIKE ? OR f.content MATCH ? ORDER BY s.created_at DESC",
                    (like, q),
                ).fetchall()
            except Exception:
                # If MATCH fails (bad query), fallback to LIKE
                sess_rows = con.execute(
                    "SELECT DISTINCT s.id, s.title FROM sessions s LEFT JOIN messages m ON s.id=m.session_id "
                    "WHERE s.title LIKE ? OR m.content LIKE ? ORDER BY s.created_at DESC",
                    (like, like),
                ).fetchall()
        else:
            sess_rows = con.execute(
                "SELECT DISTINCT s.id, s.title FROM sessions s LEFT JOIN messages m ON s.id=m.session_id "
                "WHERE s.title LIKE ? OR m.content LIKE ? ORDER BY s.created_at DESC",
                (like, like),
            ).fetchall()


        for r in sess_rows:
            sid, title = r["id"], r["title"]
            mrow = con.execute(
                "SELECT content FROM messages WHERE session_id=? AND content LIKE ? ORDER BY ts ASC LIMIT 1",
                (sid, like),
            ).fetchone()
            snippet = (mrow["content"][:200] if mrow and mrow["content"] else "")
            results.append((sid, title, snippet))
        return results

# --------------- Utilities ---------------

def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_store() -> Dict[str, Any]:
    """Build an in-memory index from the DB for sidebar/session selection."""
    sessions_meta = db_list_sessions()
    store = {"sessions": {}, "order": []}
    for s in sessions_meta:
        sid = s["id"]
        store["sessions"][sid] = {"id": sid, "title": s.get("title", sid)}
        store["order"].append(sid)
    return store


def save_store(store: Dict[str, Any]) -> None:
    """No-op; persistence handled by SQLite."""
    return None


def new_session(store: Dict[str, Any], title: str | None = None) -> str:
    sid = db_new_session(title)
    store["sessions"][sid] = {"id": sid, "title": title or "New Chat"}
    store["order"].insert(0, sid)
    (UPLOADS_DIR / sid).mkdir(parents=True, exist_ok=True)
    return sid


def get_session(store: Dict[str, Any], sid: str) -> Dict[str, Any]:
    sess = db_get_session(sid)
    return sess or {}


def add_message(store: Dict[str, Any], sid: str, role: str, content: str) -> None:
    db_add_message(sid, role, content, _now_iso())


def truncate(text: str, max_len: int = 6000) -> str:
    return text if len(text) <= max_len else (text[:max_len] + "\n... [truncated]")


# ----- KB text extraction -----

def _extract_text_for_kb(name: str, data: bytes, mime: str | None = None) -> tuple[str, str | None]:
    """
    Extract text from various file formats for Knowledge Base ingestion.
    Returns (text_content, warning_message)
    """
    ext = Path(name).suffix.lower()

    # JSON
    if ext in {".json"}:
        try:
            obj = json.loads(data.decode("utf-8", errors="ignore"))
            return (json.dumps(obj, indent=2, ensure_ascii=False), None)
        except Exception as e:
            return (data.decode("utf-8", errors="ignore"), f"JSON parse error for {name}: {e}")

    # Markdown / text
    if ext in {".md", ".markdown", ".txt"}:
        return (data.decode("utf-8", errors="ignore"), None)

    # PDF (requires pypdf)
    if ext == ".pdf":
        try:
            from pypdf import PdfReader  # type: ignore
        except Exception:
            return ("", "PDF support requires 'pypdf'. Install with: pip install pypdf")
        try:
            import io
            reader = PdfReader(io.BytesIO(data))
            pages = []
            for p in reader.pages:
                pages.append(p.extract_text() or "")
            return ("\n\n".join(pages).strip(), None)
        except Exception as e:
            return ("", f"Failed to extract PDF text for {name}: {e}")

    # Excel files (requires openpyxl or pandas)
    if ext in {".xlsx", ".xls"}:
        try:
            import pandas as pd
            import io

            # Read all sheets
            excel_file = pd.ExcelFile(io.BytesIO(data))
            sheets_text = []

            for sheet_name in excel_file.sheet_names:
                df = pd.read_excel(excel_file, sheet_name=sheet_name)
                sheets_text.append(f"## Sheet: {sheet_name}\n\n")

                # Convert dataframe to markdown-like text
                # Include column headers
                sheets_text.append("| " + " | ".join(str(col) for col in df.columns) + " |\n")
                sheets_text.append("|" + "|".join(["---" for _ in df.columns]) + "|\n")

                # Include rows (limit to first 1000 rows to avoid huge files)
                for idx, row in df.head(1000).iterrows():
                    sheets_text.append("| " + " | ".join(str(val) for val in row.values) + " |\n")

                if len(df) > 1000:
                    sheets_text.append(f"\n... ({len(df) - 1000} more rows)\n")

                sheets_text.append("\n")

            return ("".join(sheets_text), None)
        except ImportError:
            return ("", "Excel support requires 'pandas' and 'openpyxl'. Install with: pip install pandas openpyxl")
        except Exception as e:
            return ("", f"Failed to extract Excel text for {name}: {e}")

    # Word documents (requires python-docx)
    if ext in {".docx"}:
        try:
            from docx import Document  # type: ignore
            import io

            doc = Document(io.BytesIO(data))
            paragraphs = []

            for para in doc.paragraphs:
                if para.text.strip():
                    paragraphs.append(para.text)

            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = " | ".join(cell.text.strip() for cell in row.cells)
                    if row_text.strip():
                        paragraphs.append(row_text)

            return ("\n\n".join(paragraphs), None)
        except ImportError:
            return ("", "Word document support requires 'python-docx'. Install with: pip install python-docx")
        except Exception as e:
            return ("", f"Failed to extract Word document text for {name}: {e}")

    # PowerPoint files (requires python-pptx)
    if ext in {".pptx"}:
        try:
            from pptx import Presentation  # type: ignore
            import io

            prs = Presentation(io.BytesIO(data))
            slides_text = []

            for slide_num, slide in enumerate(prs.slides, 1):
                slides_text.append(f"## Slide {slide_num}\n\n")

                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        slides_text.append(shape.text + "\n")

                slides_text.append("\n")

            return ("".join(slides_text), None)
        except ImportError:
            return ("", "PowerPoint support requires 'python-pptx'. Install with: pip install python-pptx")
        except Exception as e:
            return ("", f"Failed to extract PowerPoint text for {name}: {e}")

    # Image files with OCR (requires pytesseract and PIL)
    if ext in {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff"}:
        try:
            from PIL import Image  # type: ignore
            import pytesseract  # type: ignore
            import io

            image = Image.open(io.BytesIO(data))
            text = pytesseract.image_to_string(image)

            if text.strip():
                return (f"# Image: {name}\n\n{text}", None)
            else:
                return ("", f"No text found in image {name}")
        except ImportError:
            return ("", "Image OCR requires 'pytesseract' and 'Pillow'. Install with: pip install pytesseract Pillow\nAlso install Tesseract OCR: https://github.com/tesseract-ocr/tesseract")
        except Exception as e:
            return ("", f"Failed to extract text from image {name}: {e}")

    # Fallback attempt to decode as text
    try:
        return (data.decode("utf-8", errors="ignore"), None)
    except Exception:
        return ("", f"Unsupported file type for {name}")


# --------------- LLM ---------------

def ensure_client() -> LLMClient | None:
    if "llm_client" in st.session_state:
        return st.session_state["llm_client"]
    try:
        selected = db_get_setting("llm_provider")
        provider = selected or LLM_PROVIDER_OVERRIDE
        LOGGER.info(f"ensure_client: init provider={provider or '(default)'} config={LLM_CONFIG_PATH}")
        client = LLMClient(str(LLM_CONFIG_PATH), provider_override=provider)
        LOGGER.info(
            "ensure_client: ready provider=%s model=%s endpoint=%s",
            getattr(client, "provider", None),
            getattr(client, "model", None),
            getattr(client, "endpoint", None),
        )
        st.session_state["llm_client"] = client
        return client
    except Exception as e:
        LOGGER.exception("ensure_client: failed to initialize LLMClient")
        st.error(f"LLM client not ready: {e}")
        return None



# Get default temperature from runtime config
def _get_default_chat_temperature() -> float:
    if _HAS_RUNTIME_CONFIG:
        return get_streamlit_chat_temperature()
    return 0.2


def chat_complete(messages: List[Dict[str, str]], temperature: float = None) -> str:
    # Use runtime config temperature if not explicitly provided
    if temperature is None:
        temperature = _get_default_chat_temperature()
    client = ensure_client()
    if not client:
        LOGGER.warning("chat_complete: no LLM client available")
        return ""

    # Ensure a run context exists (one per Streamlit session)
    try:
        if "llm_run_ctx" not in st.session_state:
            llm_profile = f"{getattr(client, 'provider', 'provider')}_{getattr(client, 'model', 'model')}"
            run_cfg = {"ui": "streamlit", "provider": getattr(client, "provider", None), "model": getattr(client, "model", None)}
            st.session_state["llm_run_ctx"] = llm_start_run(
                agent_name="mss_qe_chatbot",
                document_type="chat",
                llm_profile=llm_profile,
                run_configuration=run_cfg,
            )
    except Exception:
        LOGGER.exception("chat_complete: failed to start run context")

    try:
        LOGGER.info(
            "chat_complete: calling provider=%s model=%s msgs=%d temp=%.2f",
            getattr(client, "provider", None), getattr(client, "model", None), len(messages), temperature,
        )
        start = time.perf_counter()
        resp = client.chat(messages=messages, temperature=temperature)
        dur = time.perf_counter() - start
        content = ""
        try:
            content = resp["choices"][0]["message"]["content"]
        except Exception:
            content = ""
        LOGGER.info("chat_complete: got response len=%d in %.2fs", len(content), dur)

        # Telemetry: individual prompt + update run
        try:
            usage = resp.get("usage") if isinstance(resp, dict) else None
            extra = {"session_id": st.session_state.get("current_sid")}
            prompt_path = llm_log_prompt(
                st.session_state.get("llm_run_ctx", {}),
                llm_provider=getattr(client, "provider", None) or "",
                model_name=getattr(client, "model", None),
                messages=messages,
                response_text=content or "",
                usage=usage,
                extra_meta=extra,
            )
            llm_update_run(
                st.session_state.get("llm_run_ctx", {}),
                prompt_file_path=prompt_path,
                usage=usage,
                status="success",
                documents_processed_delta=0,
            )
        except Exception:
            LOGGER.exception("chat_complete: failed to write telemetry")

        return content
    except Exception as e:
        LOGGER.exception("chat_complete: request failed")
        st.error(f"Chat failed: {e}")
        return ""


# --------------- UI helpers ---------------
def sanitize_text(s: Any) -> str:
    try:
        if not isinstance(s, str):
            s = str(s)
        # Drop any surrogate code points that can't be encoded to UTF-8
        return s.encode("utf-8", "ignore").decode("utf-8", "ignore")
    except Exception:
        try:
            return "".join(ch for ch in s if not (0xD800 <= ord(ch) <= 0xDFFF))
        except Exception:
            return ""


def copy_button(text: str, key: str):
    """Render a small copy-to-clipboard button for the given text."""
    safe = sanitize_text(text)
    try:
        payload = json.dumps(safe)
    except Exception:
        payload = json.dumps(str(safe))
    components.html(
        f"""
        <div style='text-align:right;margin-top:4px;'>
          <button onclick='navigator.clipboard.writeText({payload});' style='font-size:12px;padding:4px 8px;'>Copy</button>
        </div>
        """,
        height=40,
    )
def safe_filename(name: str) -> str:
    keep = [c if c.isalnum() or c in (" ", "-", "_") else "_" for c in name]
    return ("".join(keep)).strip().strip("._ ") or "chat"


def session_to_markdown(sess: Dict[str, Any]) -> str:
    lines: list[str] = []
    title = sanitize_text(sess.get("title", "Chat"))
    created = sanitize_text(sess.get("created_at", ""))
    memory = sanitize_text((sess.get("memory") or "").strip())
    lines.append(f"# {title}")
    if created:
        lines.append(f"Created: {created}")
    lines.append("")
    if memory:
        lines.append("## Memory\n")
        lines.append(memory)
        lines.append("")
    for m in sess.get("messages", []):
        role = m.get("role", "assistant").title()
        ts = sanitize_text(m.get("ts", ""))
        lines.append(f"## {role}{f' ({ts})' if ts else ''}")
        lines.append("")
        lines.append(sanitize_text(m.get("content", "")))
        lines.append("\n---\n")
    return "\n".join(lines).strip()


def session_to_json(sess: Dict[str, Any]) -> str:
    try:
        safe_messages = []
        for m in sess.get("messages", []):
            safe_messages.append({**m, "content": sanitize_text(m.get("content", ""))})
        safe_sess = {
            **sess,
            "messages": safe_messages,
            "title": sanitize_text(sess.get("title", "")),
            "memory": sanitize_text((sess.get("memory") or "")),
            "created_at": sanitize_text(sess.get("created_at", "")),
        }
        return sanitize_text(json.dumps(safe_sess, indent=2, ensure_ascii=False))
    except Exception:
        try:
            return sanitize_text(json.dumps(sess, indent=2))
        except Exception:
            return "{}"



def sidebar(store: Dict[str, Any]):
    st.sidebar.title("Sessions")
    # Mode switch
    mode = st.sidebar.radio("Mode", ["Chat", "Settings"], index=0, key="sidebar_mode")
    if mode == "Settings":
        render_settings()
        return


    # New chat
    if st.sidebar.button("➕ New chat", use_container_width=True):
        sid = new_session(store)
        st.session_state["current_sid"] = sid
        save_store(store)
        st.rerun()

    # Search (DB-backed)
    q = st.sidebar.text_input("Search history", placeholder="Search across all chats...")
    if q:
        results = db_search_sessions(q)
        st.sidebar.markdown(f"Found {len(results)} matching chat(s)")
        for sid, title, snippet in results[:50]:
            cols = st.sidebar.columns([3,1])
            safe_title = sanitize_text(title)
            safe_snippet = sanitize_text(snippet)
            with cols[0]:
                if st.button(f"Open: {safe_title}", key=f"search_open_{sid}"):
                    st.session_state["current_sid"] = sid
                    st.rerun()
            with cols[1]:
                st.caption(truncate(safe_snippet, 160))

    # Session list (ChatGPT-like) — hide empty placeholder sessions
    st.sidebar.subheader("Chats")
    shown = 0
    for sid in list(store.get("order", [])):
        sess_row = db_get_session(sid)
        if not sess_row:
            continue
        title = sanitize_text(sess_row.get("title") or sid)
        msg_count = len(sess_row.get("messages") or [])
        if msg_count == 0 and title.strip().lower() == "new chat":
            # Hide placeholder sessions with no content
            continue
        row = st.sidebar.container()
        cols = row.columns([8, 1, 1])
        with cols[0]:
            if st.button(title or sid, key=f"open_{sid}", use_container_width=True):
                st.session_state["current_sid"] = sid
                st.rerun()
        with cols[1]:
            pop = getattr(st, "popover", None)
            if pop is not None:
                with pop("⋯"):
                    new_name = st.text_input("Rename", value=title, key=f"sess_name_{sid}")
                    if st.button("Save name", key=f"sess_rename_{sid}"):
                        db_update_title(sid, (new_name or "").strip()[:120] or "Chat")
                        st.session_state["store"] = load_store()
                        st.rerun()
                    st.markdown("---")
                    if st.button("🗑️ Delete", key=f"sess_delete_{sid}"):
                        db_delete_session(sid)
                        new_store = load_store()
                        st.session_state["store"] = new_store
                        if st.session_state.get("current_sid") == sid:
                            st.session_state["current_sid"] = new_store["order"][0] if new_store["order"] else None
                        st.rerun()
            else:
                # Fallback: small delete button
                if st.button("🗑️", key=f"sess_del_{sid}"):
                    db_delete_session(sid)
                    new_store = load_store()
                    st.session_state["store"] = new_store
                    if st.session_state.get("current_sid") == sid:
                        st.session_state["current_sid"] = new_store["order"][0] if new_store["order"] else None
                    st.rerun()
        with cols[2]:
            st.caption(str(msg_count))
        shown += 1

    if shown == 0:
        st.sidebar.info("No chats yet. Click 'New chat' to start.")

    # Quick cleanup for empty placeholders created earlier
    if st.sidebar.button("Remove empty 'New Chat' sessions", key="cleanup_empty"):
        for sid in list(store.get("order", [])):
            s = db_get_session(sid)
            if s and (not s.get("messages") or len(s.get("messages")) == 0) and (s.get("title"," ").strip().lower() == "new chat"):
                db_delete_session(sid)
        st.session_state["store"] = load_store()
        if st.session_state.get("current_sid") and st.session_state["current_sid"] not in st.session_state["store"]["sessions"]:
            st.session_state["current_sid"] = st.session_state["store"]["order"][0] if st.session_state["store"]["order"] else None
        st.rerun()

    # Context and memory controls
    st.sidebar.markdown("---")
    st.sidebar.subheader("Context")
    st.session_state.setdefault("use_context", True)
    st.session_state.setdefault("context_len", 8)
    st.session_state["use_context"] = st.sidebar.checkbox("Include previous messages", value=st.session_state["use_context"])  # noqa
    st.session_state["context_len"] = st.sidebar.slider("Messages to include", 2, 40, st.session_state["context_len"])  # noqa

    st.sidebar.subheader("Memory")
    st.session_state.setdefault("use_memory", True)
    st.session_state["use_memory"] = st.sidebar.checkbox("Include session memory", value=st.session_state["use_memory"])  # noqa

    # Clear / Delete session with confirmation
    st.sidebar.markdown("---")
    sid_current = st.session_state.get("current_sid")
    st.session_state.setdefault("confirm_delete", False)
    st.session_state.setdefault("confirm_clear", False)

    c1, c2 = st.sidebar.columns(2)
    with c1:
        if st.button("🧹 Clear messages", use_container_width=True) and sid_current in store.get("sessions", {}):
            st.session_state["confirm_clear"] = True
    with c2:
        if st.button("🗑️ Delete chat", use_container_width=True) and sid_current in store.get("sessions", {}):
            st.session_state["confirm_delete"] = True

    if st.session_state.get("confirm_clear") and sid_current in store.get("sessions", {}):
        st.sidebar.warning("Clear all messages in this chat? This cannot be undone.")
        cc1, cc2 = st.sidebar.columns(2)
        if cc1.button("Confirm", key="confirm_clear_btn"):
            db_clear_messages(sid_current)
            # refresh
            st.session_state["store"] = load_store()
            st.session_state["confirm_clear"] = False
            st.rerun()
        if cc2.button("Cancel", key="cancel_clear_btn"):
            st.session_state["confirm_clear"] = False

    if st.session_state.get("confirm_delete") and sid_current in store.get("sessions", {}):
        st.sidebar.error("Delete this chat entirely? This cannot be undone.")
        dc1, dc2 = st.sidebar.columns(2)
        if dc1.button("Confirm", key="confirm_delete_btn"):
            db_delete_session(sid_current)
            # refresh store and switch to next
            new_store = load_store()
            st.session_state["store"] = new_store
            st.session_state["current_sid"] = new_store["order"][0] if new_store["order"] else new_session(new_store)
            st.session_state["confirm_delete"] = False
            st.rerun()
        if dc2.button("Cancel", key="cancel_delete_btn"):
            st.session_state["confirm_delete"] = False


def render_chat(sess: Dict[str, Any]):
    if not sess:
        st.info("Start a new chat on the left.")
        return

    # Top bar: title with inline rename + actions popover (ChatGPT-like)
    sid = sess.get("id", "")
    title_current = sess.get("title", "Chat")
    md_export = session_to_markdown(sess)
    json_export = session_to_json(sess)
    fname_base = safe_filename(f"{sess.get('title','chat')}_{(sess.get('created_at','') or '')[:10]}")

    st.session_state.setdefault("rename_mode", False)
    c1, c2, c3 = st.columns([8, 1, 1])
    with c1:
        if st.session_state.get("rename_mode"):
            new_title = st.text_input("Rename chat", value=title_current, key=f"rename_title_{sid}")
            sc1, sc2 = st.columns([1,1])
            if sc1.button("Save", key=f"rename_save_{sid}"):
                if new_title.strip():
                    db_update_title(sid, new_title.strip()[:120])
                    st.session_state["store"] = load_store()
                st.session_state["rename_mode"] = False
                st.rerun()
            if sc2.button("Cancel", key=f"rename_cancel_{sid}"):
                st.session_state["rename_mode"] = False
        else:
            st.markdown(f"### {sanitize_text(title_current)}")
    with c2:
        if not st.session_state.get("rename_mode"):
            if st.button("✏️", help="Rename chat", key=f"rename_toggle_{sid}"):
                st.session_state["rename_mode"] = True
    with c3:
        pop = getattr(st, "popover", None)
        if pop is not None:
            with pop("⋯"):
                st.caption("Chat actions")
                copy_button(md_export, key=f"copy_all_{sid}")
                st.download_button("Export .md", data=md_export, file_name=f"{fname_base}.md", mime="text/markdown")
                st.download_button("Export .json", data=json_export, file_name=f"{fname_base}.json", mime="application/json")
                st.markdown("---")
                note_val = st.text_area("Memory note", key=f"mem_note_{sid}", height=100)
                if st.button("Save note", key=f"save_note_{sid}") and note_val.strip():
                    db_append_memory(sid, note_val.strip())
                    st.success("Saved note to session memory.")
                    st.rerun()
                st.markdown("---")
                if st.button("🧹 Clear messages", key=f"clear_msgs_{sid}"):
                    db_clear_messages(sid)
                    st.session_state["store"] = load_store()
                    st.rerun()
                if st.button("🗑️ Delete chat", key=f"delete_chat_{sid}"):
                    db_delete_session(sid)
                    new_store = load_store()
                    st.session_state["store"] = new_store
                    st.session_state["current_sid"] = new_store["order"][0] if new_store["order"] else new_session(new_store)
                    st.rerun()
        else:
            # Fallback: show buttons inline if st.popover is unavailable
            cols = st.columns([1,1])
            with cols[0]:
                st.download_button("Export .md", data=md_export, file_name=f"{fname_base}.md", mime="text/markdown")
            with cols[1]:
                st.download_button("Export .json", data=json_export, file_name=f"{fname_base}.json", mime="application/json")

    # Show messages
    for i, m in enumerate(sess.get("messages", [])):
        with st.chat_message(m.get("role", "assistant")):
            content = m.get("content", "")
            ts = m.get("ts")
            if ts:
                st.caption(sanitize_text(ts))
            safe_content = sanitize_text(content)
            st.markdown(safe_content)
            copy_button(safe_content, key=f"{sess.get('id','')}_{i}")

    # Copy last assistant message helper
    last_assistant = next((m for m in reversed(sess.get("messages", [])) if m.get("role") == "assistant"), None)
    if last_assistant:
        with st.expander("Copy last response", expanded=False):
            safe_last = sanitize_text(last_assistant.get("content", ""))
            st.code(safe_last)
            st.download_button("Download response", data=safe_last, file_name="assistant_response.md")


def handle_input(store: Dict[str, Any], sid: str):
    sess = get_session(store, sid)
    if not sess:
        return

    # Plain inputs (no form)
    prompt = st.text_area("Your prompt", height=150, key="prompt_text", placeholder="Type your question or instruction...")
    uploads = st.file_uploader("Upload files (optional)", accept_multiple_files=True, key="prompt_uploads")
    submit = st.button("Send", use_container_width=True, key="send_btn")

    # Utilities outside the form (avoid multi-submit quirks)
    colA, colB = st.columns([1,1])
    with colA:
        if st.button("Rename chat", use_container_width=True, key="rename_btn"):
            title_src = (st.session_state.get("prompt_text") or "").strip()
            if title_src:
                db_update_title(sid, title_src[:120])
                st.session_state["store"] = load_store()
                st.success("Renamed chat from the prompt text.")
                st.rerun()
            else:
                st.info("Enter a title in the prompt box and click 'Rename chat'.")
    with colB:
        if st.button("Save a memory note", use_container_width=True, key="memorize_btn"):
            note_src = (st.session_state.get("prompt_text") or "").strip()
            if note_src:
                db_append_memory(sid, note_src)
                st.success("Saved note to session memory.")
                st.rerun()
            else:
                st.info("Enter a note in the prompt box and click 'Save a memory note'.")

    # Submit prompt
    LOGGER.info(
        "handle_input: submit=%s prompt_len=%d uploads=%d",
        submit,
        len((prompt or "").strip()),
        len(uploads) if uploads else 0,
    )
    if submit and ((prompt or "").strip() or uploads):
        LOGGER.info(
            "submit: sid=%s prompt_len=%d uploads=%d",
            sid,
            len((prompt or "").strip()),
            len(uploads) if uploads else 0,
        )

        # Build user content with attachments
        attachment_texts = []
        if uploads:
            for f in uploads:
                dest = (UPLOADS_DIR / sid / f.name)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(f.getbuffer())
                # Try decode to text
                try:
                    text = f.getvalue().decode("utf-8", errors="ignore")
                    attachment_texts.append(f"# File: {f.name}\n\n{truncate(text, 6000)}")
                except Exception:
                    attachment_texts.append(f"# File: {f.name}\n(binary or non-text content)")
        user_content = "\n\n".join(attachment_texts + [prompt.strip()]) if prompt else "\n\n".join(attachment_texts)

        add_message(store, sid, "user", user_content)
        # Refresh session from DB so history includes the new user message
        sess = get_session(store, sid)

        # Build context for the LLM
        msgs: List[Dict[str, str]] = []
        msgs.append({"role": "system", "content": "You are a helpful assistant. Respond in Markdown."})
        if st.session_state.get("use_memory") and sess.get("memory"):
            msgs.append({"role": "system", "content": f"Session memory (notes):\n{sess['memory']}"})
        # Knowledge Base retrieval and local-only policy
        kb_enabled = get_setting_bool("kb_enabled", True)
        use_local_only = get_setting_bool("use_local_only", False)
        if kb_enabled or use_local_only:
            query_text = (prompt or "").strip()
            # Get active collection from session state
            active_kb_collection = st.session_state.get("active_kb_collection")
            # Use runtime config for search limit
            kb_cfg = get_streamlit_kb_config() if _HAS_RUNTIME_CONFIG else {}
            chat_limit = kb_cfg.get("search_limit_chat", 5)
            kb_results = db_kb_search(query_text or "*", limit=chat_limit, collection_id=active_kb_collection)
            LOGGER.info("kb: enabled=%s local_only=%s collection=%s query='%s' hits=%d", kb_enabled, use_local_only, active_kb_collection, query_text[:100], len(kb_results))

            if kb_results:
                kb_chunks = []
                max_chars = get_setting_int('kb_max_chars', 1200)
                for d in kb_results:
                    # Use smart excerpt extraction to find relevant sections
                    excerpt = _extract_relevant_excerpt(d.get('text_content',''), query_text, max_chars)
                    kb_chunks.append(f"### {d.get('filename','(untitled)')}\n\n{excerpt}")
                    LOGGER.info("kb: including doc '%s' (excerpt: %d chars from %d total)",
                               d.get('filename','(untitled)'), len(excerpt), len(d.get('text_content','')))
                msgs.append({
                    "role": "system",
                    "content": "Knowledge Base Excerpts:\n\n" + "\n\n---\n\n".join(kb_chunks)
                })
                # Show user that KB is being used
                st.info(f"📚 Using {len(kb_results)} document(s) from Knowledge Base")
            else:
                LOGGER.warning("kb: no results found for query '%s'", query_text[:100])
                if use_local_only:
                    st.warning("⚠️ No relevant documents found in Knowledge Base for your query.")

            if use_local_only:
                msgs.append({
                    "role": "system",
                    "content": (
                        "Answer ONLY using the Knowledge Base Excerpts above and the chat history. "
                        "If the information is insufficient, reply: 'I don\u2019t know based on the provided documents.' "
                        "Do not use external or general knowledge or browse the web."
                    )
                })
            elif kb_enabled:
                msgs.append({
                    "role": "system",
                    "content": "Prefer using the Knowledge Base Excerpts when relevant."
                })

        if st.session_state.get("use_context"):
            k = st.session_state.get("context_len", 8)
            history = sess.get("messages", [])[-k:]
            msgs.extend({"role": m["role"], "content": m["content"]} for m in history)
        else:
            msgs.append({"role": "user", "content": user_content})

        # Call LLM
        LOGGER.info("chat: calling LLM with msgs=%d", len(msgs))
        with st.spinner("Thinking..."):
            reply = chat_complete(msgs)

        if not reply:
            LOGGER.warning("chat: empty reply from LLM")
        if reply:
            LOGGER.info("chat: assistant reply len=%d", len(reply))
            add_message(store, sid, "assistant", reply)
            save_store(store)
            st.rerun()
    elif submit:
        LOGGER.info("submit: ignored (empty) – no text and no uploads")

def chat_composer(store: Dict[str, Any], sid: str):
    """Bottom composer with chat_input and optional attachments (ChatGPT-like)."""
    sess = get_session(store, sid)
    if not sess:
        return

    # Attachments just above the chat input
    st.session_state.setdefault("attach_version", 0)
    att_key = f"chat_attachments_{sid}_{st.session_state['attach_version']}"
    files = st.file_uploader(
        "Attach files (optional)", accept_multiple_files=True, key=att_key
    )

    ci = getattr(st, "chat_input", None)
    typed = ci("Message MSS QE Chatbot…") if ci else None

    if typed:
        prompt = typed.strip()
        LOGGER.info("chat_input: received text len=%d attachments=%d", len(prompt), len(files) if files else 0)

        # Build user content with attachments
        attachment_texts = []
        if files:
            for f in files:
                dest = (UPLOADS_DIR / sid / f.name)
                dest.parent.mkdir(parents=True, exist_ok=True)
                try:
                    dest.write_bytes(f.getbuffer())
                except Exception:
                    pass
                # Try decode to text
                try:
                    text = f.getvalue().decode("utf-8", errors="ignore")
                    attachment_texts.append(f"# File: {f.name}\n\n{truncate(text, 6000)}")
                except Exception:
                    attachment_texts.append(f"# File: {f.name}\n(binary or non-text content)")
        user_content = "\n\n".join(attachment_texts + [prompt]) if prompt else "\n\n".join(attachment_texts)

        add_message(store, sid, "user", user_content)
        # Refresh session from DB so history includes the new user message
        sess = get_session(store, sid)

        # Build context for the LLM
        msgs: List[Dict[str, str]] = []
        msgs.append({"role": "system", "content": "You are a helpful assistant. Respond in Markdown."})
        if st.session_state.get("use_memory") and sess.get("memory"):
            msgs.append({"role": "system", "content": f"Session memory (notes):\n{sess['memory']}"})

        kb_enabled = get_setting_bool("kb_enabled", True)
        use_local_only = get_setting_bool("use_local_only", False)
        if kb_enabled or use_local_only:
            query_text = prompt
            # Get active collection from session state
            active_kb_collection = st.session_state.get("active_kb_collection")
            kb_results = db_kb_search(query_text or "*", limit=get_setting_int("kb_max_docs", 5), collection_id=active_kb_collection)
            LOGGER.info("kb: enabled=%s local_only=%s collection=%s query='%s' hits=%d", kb_enabled, use_local_only, active_kb_collection, query_text[:100] if query_text else "", len(kb_results))

            if kb_results:
                kb_chunks = []
                max_chars = get_setting_int('kb_max_chars', 1200)
                for d in kb_results:
                    # Use smart excerpt extraction to find relevant sections
                    excerpt = _extract_relevant_excerpt(d.get('text_content',''), query_text, max_chars)
                    kb_chunks.append(f"### {d.get('filename','(untitled)')}\n\n{excerpt}")
                    LOGGER.info("kb: including doc '%s' (excerpt: %d chars from %d total)",
                               d.get('filename','(untitled)'), len(excerpt), len(d.get('text_content','')))
                msgs.append({
                    "role": "system",
                    "content": "Knowledge Base Excerpts:\n\n" + "\n\n---\n\n".join(kb_chunks)
                })
                # Show user that KB is being used
                st.info(f"📚 Using {len(kb_results)} document(s) from Knowledge Base")
            else:
                LOGGER.warning("kb: no results found for query '%s'", query_text[:100] if query_text else "")
                if use_local_only:
                    st.warning("⚠️ No relevant documents found in Knowledge Base for your query.")
            if use_local_only:
                msgs.append({
                    "role": "system",
                    "content": (
                        "Answer ONLY using the Knowledge Base Excerpts above and the chat history. "
                        "If the information is insufficient, reply: 'I don’t know based on the provided documents.' "
                        "Do not use external or general knowledge or browse the web."
                    )
                })
            elif kb_enabled:
                msgs.append({
                    "role": "system",
                    "content": "Prefer using the Knowledge Base Excerpts when relevant."
                })

        if st.session_state.get("use_context"):
            k = st.session_state.get("context_len", 8)
            history = sess.get("messages", [])[-k:]
            msgs.extend({"role": m["role"], "content": m["content"]} for m in history)
        else:
            msgs.append({"role": "user", "content": user_content})

        # Call LLM
        LOGGER.info("chat: calling LLM with msgs=%d", len(msgs))
        with st.spinner("Thinking..."):
            reply = chat_complete(msgs)

        if not reply:
            LOGGER.warning("chat: empty reply from LLM")
        if reply:
            LOGGER.info("chat: assistant reply len=%d", len(reply))
            add_message(store, sid, "assistant", reply)
            save_store(store)

        # Clear attachments for next message by bumping version
        st.session_state["attach_version"] += 1
        st.rerun()



# --------------- Main ---------------

def main():
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    st.title(APP_TITLE)

    # Load .env from repository root for API keys referenced by config/llm_config.json
    try:
        load_dotenv(dotenv_path=DOTENV_PATH)
    except Exception:
        # fallback to default discovery
        load_dotenv()

    try:
        LOGGER.info("streamlit: version=%s", getattr(st, "__version__", "unknown"))
    except Exception:
        pass

    LOGGER.info("main: start")
    # Initialize DB and store/current session
    db_init()
    LOGGER.info("env: loaded .env exists=%s path=%s", DOTENV_PATH.exists(), DOTENV_PATH)

    store = st.session_state.get("store") or load_store()
    st.session_state["store"] = store
    LOGGER.info("db: initialized; sessions=%d", len(store["sessions"]))

    if "current_sid" not in st.session_state or st.session_state["current_sid"] not in store["sessions"]:
        # Prefer an existing chat if available; create only if none exists
        if store["order"]:
            chosen_sid = store["order"][0]
            st.session_state["current_sid"] = chosen_sid
            LOGGER.info("session: selected existing sid=%s", chosen_sid)
        else:
            default_sid = new_session(store)
            st.session_state["current_sid"] = default_sid
            LOGGER.info("session: created default sid=%s", default_sid)


    # Sidebar and page mode
    sidebar(store)
    mode = st.session_state.get("sidebar_mode", "Chat")

    if mode == "Settings":
        st.header("⚙️ Settings")
        st.info("Use the sidebar to configure toggles and manage the Knowledge Base.")
        return

    # Chat page: chat transcript + bottom composer (ChatGPT-like)
    current_sid = st.session_state["current_sid"]
    render_chat(get_session(store, current_sid))
    st.divider()
    chat_composer(store, current_sid)


if __name__ == "__main__":
    main()

