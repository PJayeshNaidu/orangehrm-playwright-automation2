"""Unified, backward-compatible reader for Learn-mode raw logs.

V1 logs repeat full DOM snapshots at every interaction.  V2 logs retain page
keyframes and compact event deltas.  Consumers should use this module instead
of inspecting either wire format directly.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional


def resolve_raw_log_path(raw_log_path: Path | str, auto_prune: bool = True) -> Path:
    """Resolve a raw log path to its optimized pruned version if available or needed.

    If the file is already pruned (or <= 20 MB), returns it directly.
    If a companion `*_pruned_version.json` or `*_pruned.json` exists, returns that.
    If the file is bloated (> 20 MB) and no companion exists, runs `RawLogPruner`
    to produce the compact representation transparently.
    """
    path = Path(raw_log_path)
    if not path.exists():
        for alt_name in [f"{path.stem}_pruned_version.json", f"{path.stem}_pruned.json"]:
            companion = path.parent / alt_name
            if companion.exists():
                return companion
        return path

    if "pruned" in path.stem:
        return path

    for alt_name in [f"{path.stem}_pruned_version.json", f"{path.stem}_pruned.json"]:
        companion = path.parent / alt_name
        if companion.exists():
            print(f"[rawlog_reader] Found companion pruned log, reading: {companion.name}")
            return companion

    if path.parent.name == "raw_logs":
        root_dir = path.parent.parent
        for alt_name in [f"{path.stem}_pruned_version.json", f"{path.stem}_pruned.json"]:
            companion = root_dir / alt_name
            if companion.exists():
                print(f"[rawlog_reader] Found companion pruned log, reading: {companion.name}")
                return companion

    if auto_prune:
        try:
            file_size = path.stat().st_size
            if file_size > 20_000_000:
                import sys
                repo_root = Path(__file__).resolve().parent.parent
                if str(repo_root) not in sys.path:
                    sys.path.insert(0, str(repo_root))
                from rawlog_pruner_engine.pruner import RawLogPruner
                pruned_out = path.parent / f"{path.stem}_pruned_version.json"
                print(f"[rawlog_reader] NOTICE: Raw log ({file_size / (1024*1024):.1f} MB) exceeds 20 MB threshold. Auto-pruning to: {pruned_out.name}")
                pruner = RawLogPruner(path, pruned_out, output_format="original")
                pruner.prune()
                if pruned_out.exists():
                    print(f"[rawlog_reader] Swapped target path to pruned version: {pruned_out.name}")
                    return pruned_out
        except Exception as exc:
            print(f"[rawlog_reader] Auto-pruning skipped: {exc}")

    return path


class RawLogReader:
    def __init__(self, raw_log_path: Path | str, auto_prune: bool = True):
        self.raw_path = Path(raw_log_path)
        self.path = resolve_raw_log_path(self.raw_path, auto_prune=auto_prune)
        self.data: Dict[str, Any] = {}
        if self.path.exists():
            loaded = json.loads(self.path.read_text(encoding="utf-8"))
            self.data = loaded if isinstance(loaded, dict) else {"events": loaded}
        self.version = str(self.data.get("schema_version", "1.0"))
        self.is_v2 = self.version.startswith("2.")

    def get_events(self) -> List[Dict[str, Any]]:
        events = self.data.get("events", [])
        return [event for event in events if isinstance(event, dict)] if isinstance(events, list) else []

    def get_all_unique_controls(self) -> Dict[str, Dict[str, Any]]:
        if self.is_v2:
            catalog = self.data.get("deduplicated_catalog", {})
            if isinstance(catalog, dict):
                return {str(key): value for key, value in catalog.items() if isinstance(value, dict)}
        combined: Dict[str, Dict[str, Any]] = {}
        for snapshot in self._legacy_snapshots():
            catalog = snapshot.get("dom_metadata", snapshot)
            if isinstance(catalog, dict):
                for key, meta in catalog.items():
                    if isinstance(meta, dict):
                        combined.setdefault(str(key), meta)
        return combined

    def _legacy_snapshots(self) -> List[Dict[str, Any]]:
        # Enriched v1 snapshots contain page context.  The top-level list is a
        # flattened catalog in some older recorder versions.
        root = (self.data.get("learn_enriched") or {}).get("dom_metadata", [])
        if not isinstance(root, list) or not root:
            root = self.data.get("dom_metadata", [])
        return [snapshot for snapshot in root if isinstance(snapshot, dict)] if isinstance(root, list) else []

    def get_screen_keyframes(self) -> List[Dict[str, Any]]:
        if self.is_v2:
            frames = self.data.get("keyframes", [])
            return [frame for frame in frames if isinstance(frame, dict)] if isinstance(frames, list) else []

        frames: List[Dict[str, Any]] = []
        seen = set()
        for index, snapshot in enumerate(self._legacy_snapshots(), 1):
            pathname = str(snapshot.get("locationPathname") or snapshot.get("url") or "/")
            if pathname in seen:
                continue
            seen.add(pathname)
            frames.append({
                "keyframe_id": f"kf_{len(frames) + 1:03d}",
                "trigger_step": snapshot.get("snapshotStep", index),
                "url": snapshot.get("url", ""),
                "pathname": pathname,
                "document_title": snapshot.get("documentTitle", ""),
                "catalog": snapshot.get("dom_metadata", {}),
                "display_fields": snapshot.get("display_fields", []),
                "readonly_fields": snapshot.get("readonly_fields", []),
                "mandatory_fields": snapshot.get("mandatory_fields", []),
                "popups": snapshot.get("popups", []),
                "inline_errors": snapshot.get("inline_errors", []),
                "messages": snapshot.get("messages", []),
            })
        return frames

    def get_screen_baseline(self, url_or_path: str) -> Optional[Dict[str, Any]]:
        target = str(url_or_path)
        for frame in self.get_screen_keyframes():
            if target in {str(frame.get("url", "")), str(frame.get("pathname", ""))}:
                return frame
        return None

    def get_event(self, step_index: int) -> Optional[Dict[str, Any]]:
        for event in self.get_events():
            if event.get("step") == step_index:
                return event
        return None

    def get_legacy_learn_view(self) -> Dict[str, Any]:
        """A compact v1-shaped view for gradual migration of consumers."""
        if not self.is_v2:
            return self.data
        frames = self.get_screen_keyframes()
        marks = (self.data.get("learn_enriched") or {}).get("human_marks", {})
        return {
            "dom_metadata": [{"dom_metadata": frame.get("catalog", {}), "locationPathname": frame.get("pathname", ""), "documentTitle": frame.get("document_title", "")} for frame in frames],
            "display_fields": [item for frame in frames for item in frame.get("display_fields", [])],
            "readonly_fields": [item for frame in frames for item in frame.get("readonly_fields", [])],
            "mandatory_fields": [item for frame in frames for item in frame.get("mandatory_fields", [])],
            "popups": [item for frame in frames for item in frame.get("popups", [])],
            "messages": [item for frame in frames for item in frame.get("messages", [])],
            "human_marked_verifications": marks.get("verification_marks", []),
            "actions": self.get_events(),
        }
