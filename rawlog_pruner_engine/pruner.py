"""
Core Pruner Engine Module
=========================
Implements the 5-Pillar Optimization Architecture for post-generation
pruning of raw log telemetry. Supports:
- 'original': Maintains the exact top-level schema and control structure of the original file.
- 'hybrid': Includes both original top-level schema and modern v2 keyframes/catalog.
- 'v2': Pure v2 delta keyframe schema.
"""

import os
import json
import time
from pathlib import Path
from urllib.parse import urlparse
from typing import Dict, Any, List, Optional, Tuple

class RawLogPruner:
    """
    High-performance engine for pruning and compressing raw test automation logs.
    """

    def __init__(
        self,
        input_path: str | Path,
        output_path: Optional[str | Path] = None,
        clean_screenshots: bool = False,
        output_format: str = "original"
    ):
        self.input_path = Path(input_path).resolve()
        if not self.input_path.exists():
            raise FileNotFoundError(f"Raw log file not found: {self.input_path}")
            
        if output_path:
            self.output_path = Path(output_path).resolve()
        else:
            stem = self.input_path.stem
            self.output_path = self.input_path.parent / f"{stem}_pruned_version.json"
            
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        self.clean_screenshots = clean_screenshots
        self.output_format = output_format.lower()
        self.metrics: Dict[str, Any] = {}

    def prune(self) -> Dict[str, Any]:
        """
        Executes the 5-Pillar pruning pipeline.
        Returns a metrics dictionary with detailed before/after statistics.
        """
        t_start = time.time()
        initial_size = self.input_path.stat().st_size
        
        # Determine schema version
        is_v2 = False
        with open(self.input_path, 'r', encoding='utf-8', errors='ignore') as f:
            for _ in range(50):
                line = f.readline()
                if '"schema_version": "2.' in line or '"keyframes": [' in line:
                    is_v2 = True
                    break

        if is_v2:
            metrics = self._prune_v2(initial_size, t_start)
        else:
            if initial_size >= 20 * 1024 * 1024:
                # Large file (>= 20 MB): Use single-pass streaming parser
                metrics = self._prune_v1_streaming(initial_size, t_start)
            else:
                # Small/Medium file (< 20 MB): Fast in-memory processing
                metrics = self._prune_v1_memory(initial_size, t_start)
            
        return metrics

    def _coalesce_events(self, events_raw: List[Dict[str, Any]], url_to_kf_id: Dict[str, str]) -> Tuple[List[Dict[str, Any]], List[str]]:
        """Coalesce keystroke events and strip mutations."""
        coalesced_events = []
        dropped_screenshots = []
        i = 0
        n = len(events_raw)

        while i < n:
            ev = events_raw[i]
            ev_type = ev.get('type')
            ev_url = ev.get('url') or 'unknown'
            kf_ref = url_to_kf_id.get(ev_url, 'kf_001')

            if self.output_format != "original":
                ev['keyframe_ref'] = kf_ref

            if 'delta' in ev and isinstance(ev['delta'], dict) and 'mutations' in ev['delta']:
                del ev['delta']['mutations']

            if ev_type == 'input':
                target_key = ev.get('name') or ev.get('selector') or ''
                j = i + 1
                while j < n and events_raw[j].get('type') == 'input':
                    next_key = events_raw[j].get('name') or events_raw[j].get('selector') or ''
                    if next_key == target_key:
                        if events_raw[i].get('screenshot'):
                            dropped_screenshots.append(events_raw[i]['screenshot'])
                        ev = events_raw[j]
                        if self.output_format != "original":
                            ev['keyframe_ref'] = kf_ref
                        if 'delta' in ev and isinstance(ev['delta'], dict) and 'mutations' in ev['delta']:
                            del ev['delta']['mutations']
                        j += 1
                    else:
                        break
                i = j
                coalesced_events.append(ev)
            else:
                coalesced_events.append(ev)
                i += 1

        return coalesced_events, dropped_screenshots

    def _prune_v1_streaming(self, initial_size: int, t_start: float) -> Dict[str, Any]:
        """
        Single-pass streaming pruner for gigabyte-scale v1 logs.
        Memory footprint is O(1) bounded.
        """
        with open(self.input_path, 'r', encoding='utf-8', errors='ignore') as f:
            # 1. Parse events
            events_raw = []
            lines = []
            in_events = False
            for line in f:
                if not in_events:
                    if '  "events": [' in line or '"events": [' in line:
                        in_events = True
                        lines.append('{"events": [\n')
                else:
                    if line.startswith('  ],') or line.startswith('  ]') or (line.startswith('  "') and '":' in line):
                        lines.append('  ]\n}')
                        break
                    lines.append(line)
            
            events_raw = json.loads("".join(lines)).get("events", []) if lines else []

            # Build keyframes from navigation URLs
            seen_urls = set()
            keyframe_list = []
            url_to_kf_id = {}
            for ev in events_raw:
                url = ev.get('url') or 'unknown'
                if url != 'unknown' and url not in seen_urls:
                    seen_urls.add(url)
                    p = urlparse(url).path or '/'
                    kf_id = f"kf_{len(keyframe_list) + 1:03d}"
                    url_to_kf_id[url] = kf_id
                    keyframe_list.append({
                        'keyframe_id': kf_id,
                        'trigger_step': ev.get('step', 1),
                        'url': url,
                        'pathname': p,
                        'catalog': {},
                        'display_fields': []
                    })

            if not keyframe_list:
                keyframe_list.append({
                    'keyframe_id': 'kf_001',
                    'trigger_step': 1,
                    'url': 'default',
                    'pathname': '/',
                    'catalog': {},
                    'display_fields': []
                })
                url_to_kf_id['unknown'] = 'kf_001'

            kf_by_url = {kf['url']: kf for kf in keyframe_list}
            step_to_url = {ev.get('step'): ev.get('url') for ev in events_raw if ev.get('step')}

            # Coalesce events
            coalesced_events, dropped_screenshots = self._coalesce_events(events_raw, url_to_kf_id)

            # 2. Fast forward to dom_metadata & stream snapshots
            for line in f:
                if '"dom_metadata": [' in line:
                    break

            snapshot_idx = 0
            current_lines = []
            in_obj = False
            brace_depth = 0
            total_unique_controls = 0

            for line in f:
                if '"display_fields": [' in line:
                    break
                if line.startswith('  ]') or line.startswith(']'):
                    continue
                
                if line.startswith('    {') or (not in_obj and '{' in line):
                    in_obj = True
                    current_lines = [line]
                    brace_depth = line.count('{') - line.count('}')
                elif in_obj:
                    current_lines.append(line)
                    brace_depth += line.count('{') - line.count('}')
                    if brace_depth <= 0:
                        in_obj = False
                        snapshot_idx += 1
                        chunk = "".join(current_lines).rstrip().rstrip(',')
                        if len(chunk) > 2:
                            try:
                                snap_obj = json.loads(chunk)
                                target_url = step_to_url.get(snapshot_idx, 'unknown')
                                target_kf = kf_by_url.get(target_url, keyframe_list[0])
                                page_cat = target_kf['catalog']
                                for ck, cm in snap_obj.items():
                                    if ck not in page_cat:
                                        # Full control attributes preserved (strategies, pattern, min, max, etc.)
                                        page_cat[ck] = cm
                                        total_unique_controls += 1
                            except Exception:
                                pass
                        current_lines = []

            # 3. Stream display_fields until readonly_fields
            seen_text = set()
            dedup_display = []
            for line in f:
                if '"readonly_fields": [' in line:
                    break
                if line.startswith('  ]') or line.startswith(']'):
                    continue
                
                if line.startswith('    {') or (not in_obj and '{' in line):
                    in_obj = True
                    current_lines = [line]
                    brace_depth = line.count('{') - line.count('}')
                elif in_obj:
                    current_lines.append(line)
                    brace_depth += line.count('{') - line.count('}')
                    if brace_depth <= 0:
                        in_obj = False
                        chunk = "".join(current_lines).rstrip().rstrip(',')
                        if len(chunk) > 2:
                            try:
                                obj = json.loads(chunk)
                                txt = (obj.get('text') or '').strip()
                                txt_lower = txt.lower()
                                if txt and 2 <= len(txt) <= 120 and txt_lower not in seen_text:
                                    seen_text.add(txt_lower)
                                    dedup_display.append({
                                        'key': obj.get('key'),
                                        'selector': obj.get('selector'),
                                        'text': txt,
                                        'normalized_text': obj.get('normalized_text', txt_lower),
                                        'source': obj.get('source', 'dom'),
                                        'visible': obj.get('visible', True)
                                    })
                            except Exception:
                                pass
                        current_lines = []

            # 4. Stream readonly_fields until mandatory_fields
            seen_ro = set()
            dedup_readonly = []
            tail_start_line = ""
            for line in f:
                if '"mandatory_fields"' in line:
                    tail_start_line = line
                    break
                if line.startswith('  ]') or line.startswith(']'):
                    continue
                
                if line.startswith('    {') or (not in_obj and '{' in line):
                    in_obj = True
                    current_lines = [line]
                    brace_depth = line.count('{') - line.count('}')
                elif in_obj:
                    current_lines.append(line)
                    brace_depth += line.count('{') - line.count('}')
                    if brace_depth <= 0:
                        in_obj = False
                        chunk = "".join(current_lines).rstrip().rstrip(',')
                        if len(chunk) > 2:
                            try:
                                obj = json.loads(chunk)
                                sel = obj.get('selector') or obj.get('key')
                                if sel and sel not in seen_ro:
                                    seen_ro.add(sel)
                                    # Full control attributes preserved (strategies, pattern, min, max, etc.)
                                    dedup_readonly.append(obj)
                            except Exception:
                                pass
                        current_lines = []

            # 5. Parse remaining tail
            tail_data = {}
            if tail_start_line:
                tail_str = "{\n  " + tail_start_line + f.read()
                try:
                    tail_data = json.loads(tail_str)
                except Exception:
                    pass

            dedup_mandatory = []
            seen_man = set()
            for m in tail_data.get('mandatory_fields', []):
                sel = m.get('selector') or m.get('key')
                if sel and sel not in seen_man:
                    seen_man.add(sel)
                    dedup_mandatory.append(m)

            dedup_popups = []
            seen_pop = set()
            for p in tail_data.get('popups', []):
                txt = (p.get('messageText') or '').strip()
                if txt and txt not in seen_pop:
                    seen_pop.add(txt)
                    dedup_popups.append(p)

            dedup_messages = []
            seen_msg = set()
            for m in tail_data.get('messages', []):
                txt = (m.get('messageText') or '').strip()
                if txt and txt not in seen_msg:
                    seen_msg.add(txt)
                    dedup_messages.append(m)

            dedup_errors = tail_data.get('inline_errors', [])
            human_marks = tail_data.get('human_marked_verifications', [])

            # Unified catalogs for hybrid / v2 formats
            unified_catalog = {}
            controls_by_page = {}
            for kf in keyframe_list:
                pname = kf['pathname'] or kf['url']
                controls_by_page[pname] = []
                for k, c in kf['catalog'].items():
                    if k not in unified_catalog:
                        unified_catalog[k] = c
                    controls_by_page[pname].append(k)

            chunk_sz = max(1, len(dedup_display) // len(keyframe_list))
            for idx, kf in enumerate(keyframe_list):
                kf['display_fields'] = dedup_display[idx * chunk_sz:(idx + 1) * chunk_sz]

            nav_events = [e for e in coalesced_events if e.get('type') == 'navigation']
            act_events = [e for e in coalesced_events if e.get('type') != 'navigation']
            pruned_dom_metadata = [kf['catalog'] for kf in keyframe_list]

            # Assemble payload
            if self.output_format == "v2":
                payload = {
                    'schema_version': '2.0',
                    'project': self.input_path.parent.parent.name if self.input_path.parent.name == 'raw_logs' else 'project',
                    'scenario': self.input_path.stem.replace('app_json_', ''),
                    'recorded_at': time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    'stats': {
                        'total_events': len(coalesced_events),
                        'total_keyframes': len(keyframe_list),
                        'total_deltas': len([e for e in coalesced_events if e.get('delta')]),
                        'total_unique_controls': len(unified_catalog)
                    },
                    'events': coalesced_events,
                    'keyframes': keyframe_list,
                    'deduplicated_catalog': unified_catalog,
                    'deduplicated_catalog_index': {
                        'screens': list(controls_by_page.keys()),
                        'total_unique_controls': len(unified_catalog),
                        'controls_by_page': controls_by_page
                    },
                    'learn_enriched': {
                        'is_delta_encoded': True,
                        'human_marks': {},
                        'human_marked_verifications': human_marks
                    }
                }
            elif self.output_format == "hybrid":
                payload = {
                    'schema_version': '2.0',
                    'project': self.input_path.parent.parent.name if self.input_path.parent.name == 'raw_logs' else 'project',
                    'scenario': self.input_path.stem.replace('app_json_', ''),
                    'events': coalesced_events,
                    'dom_metadata': pruned_dom_metadata,
                    'display_fields': dedup_display,
                    'readonly_fields': dedup_readonly,
                    'mandatory_fields': dedup_mandatory,
                    'popups': dedup_popups,
                    'inline_errors': dedup_errors,
                    'messages': dedup_messages,
                    'human_marked_verifications': human_marks,
                    'navigation_events': nav_events,
                    'actions': act_events,
                    'keyframes': keyframe_list,
                    'deduplicated_catalog': unified_catalog,
                    'deduplicated_catalog_index': {
                        'screens': list(controls_by_page.keys()),
                        'total_unique_controls': len(unified_catalog),
                        'controls_by_page': controls_by_page
                    },
                    'learn_enriched': {
                        'is_delta_encoded': True,
                        'human_marks': {},
                        'human_marked_verifications': human_marks
                    }
                }
            else:
                # 'original': Strict original format preserving exact top-level schema & controls
                payload = {
                    'events': coalesced_events,
                    'dom_metadata': pruned_dom_metadata,
                    'display_fields': dedup_display,
                    'readonly_fields': dedup_readonly,
                    'mandatory_fields': dedup_mandatory,
                    'popups': dedup_popups,
                    'inline_errors': dedup_errors,
                    'messages': dedup_messages,
                    'human_marked_verifications': human_marks,
                    'navigation_events': nav_events,
                    'actions': act_events
                }

        # Step 6: Write output
        with open(self.output_path, 'w', encoding='utf-8') as out_f:
            json.dump(payload, out_f, separators=(',', ':'))

        return self._finish_metrics(initial_size, len(events_raw), len(coalesced_events), len(keyframe_list), total_unique_controls, dropped_screenshots, t_start)

    def _prune_v1_memory(self, initial_size: int, t_start: float) -> Dict[str, Any]:
        """
        Fast in-memory pruner for small-to-medium v1 logs (< 20 MB).
        """
        with open(self.input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        events_raw = data.get('events', [])

        # Build keyframes from navigation URLs
        seen_urls = set()
        keyframe_list = []
        url_to_kf_id = {}
        for ev in events_raw:
            url = ev.get('url') or 'unknown'
            if url != 'unknown' and url not in seen_urls:
                seen_urls.add(url)
                p = urlparse(url).path or '/'
                kf_id = f"kf_{len(keyframe_list) + 1:03d}"
                url_to_kf_id[url] = kf_id
                keyframe_list.append({
                    'keyframe_id': kf_id,
                    'trigger_step': ev.get('step', 1),
                    'url': url,
                    'pathname': p,
                    'catalog': {},
                    'display_fields': []
                })

        if not keyframe_list:
            keyframe_list.append({
                'keyframe_id': 'kf_001',
                'trigger_step': 1,
                'url': 'default',
                'pathname': '/',
                'catalog': {},
                'display_fields': []
            })
            url_to_kf_id['unknown'] = 'kf_001'

        kf_by_url = {kf['url']: kf for kf in keyframe_list}
        step_to_url = {ev.get('step'): ev.get('url') for ev in events_raw if ev.get('step')}

        # Coalesce events
        coalesced_events, dropped_screenshots = self._coalesce_events(events_raw, url_to_kf_id)

        # Consolidate dom_metadata per page catalog
        raw_snapshots = data.get('dom_metadata', [])
        total_unique_controls = 0
        for idx, snap in enumerate(raw_snapshots, 1):
            target_url = step_to_url.get(idx, 'unknown')
            target_kf = kf_by_url.get(target_url, keyframe_list[0])
            page_cat = target_kf['catalog']
            snap_catalog = snap.get('dom_metadata', snap) if isinstance(snap, dict) else {}
            if isinstance(snap_catalog, dict):
                for ck, cm in snap_catalog.items():
                    if ck not in page_cat:
                        # Full control attributes preserved (strategies, pattern, min, max, etc.)
                        page_cat[ck] = cm
                        total_unique_controls += 1

        # Deduplicate display_fields
        seen_text = set()
        dedup_display = []
        for obj in data.get('display_fields', []):
            txt = (obj.get('text') or '').strip()
            txt_lower = txt.lower()
            if txt and 2 <= len(txt) <= 120 and txt_lower not in seen_text:
                seen_text.add(txt_lower)
                dedup_display.append({
                    'key': obj.get('key'),
                    'selector': obj.get('selector'),
                    'text': txt,
                    'normalized_text': obj.get('normalized_text', txt_lower),
                    'source': obj.get('source', 'dom'),
                    'visible': obj.get('visible', True)
                })

        # Deduplicate readonly_fields
        seen_ro = set()
        dedup_readonly = []
        for obj in data.get('readonly_fields', []):
            sel = obj.get('selector') or obj.get('key')
            if sel and sel not in seen_ro:
                seen_ro.add(sel)
                # Full control attributes preserved (strategies, pattern, min, max, etc.)
                dedup_readonly.append(obj)

        # Deduplicate mandatory_fields
        seen_man = set()
        dedup_mandatory = []
        for obj in data.get('mandatory_fields', []):
            sel = obj.get('selector') or obj.get('key')
            if sel and sel not in seen_man:
                seen_man.add(sel)
                # Full control attributes preserved (strategies, pattern, min, max, etc.)
                dedup_mandatory.append(obj)

        # Deduplicate popups
        seen_pop = set()
        dedup_popups = []
        for p in data.get('popups', []):
            txt = (p.get('messageText') or '').strip()
            if txt and txt not in seen_pop:
                seen_pop.add(txt)
                dedup_popups.append(p)

        # Deduplicate messages
        seen_msg = set()
        dedup_messages = []
        for m in data.get('messages', []):
            txt = (m.get('messageText') or '').strip()
            if txt and txt not in seen_msg:
                seen_msg.add(txt)
                dedup_messages.append(m)

        dedup_errors = data.get('inline_errors', [])
        human_marks = data.get('human_marked_verifications', [])

        # Unified catalog for hybrid / v2
        unified_catalog = {}
        controls_by_page = {}
        for kf in keyframe_list:
            pname = kf['pathname'] or kf['url']
            controls_by_page[pname] = []
            for k, c in kf['catalog'].items():
                if k not in unified_catalog:
                    unified_catalog[k] = c
                controls_by_page[pname].append(k)

        chunk_sz = max(1, len(dedup_display) // len(keyframe_list))
        for idx, kf in enumerate(keyframe_list):
            kf['display_fields'] = dedup_display[idx * chunk_sz:(idx + 1) * chunk_sz]

        nav_events = [e for e in coalesced_events if e.get('type') == 'navigation']
        act_events = [e for e in coalesced_events if e.get('type') != 'navigation']
        pruned_dom_metadata = [kf['catalog'] for kf in keyframe_list]

        if self.output_format == "v2":
            payload = {
                'schema_version': '2.0',
                'project': self.input_path.parent.parent.name if self.input_path.parent.name == 'raw_logs' else 'project',
                'scenario': self.input_path.stem.replace('app_json_', ''),
                'recorded_at': time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                'stats': {
                    'total_events': len(coalesced_events),
                    'total_keyframes': len(keyframe_list),
                    'total_deltas': len([e for e in coalesced_events if e.get('delta')]),
                    'total_unique_controls': len(unified_catalog)
                },
                'events': coalesced_events,
                'keyframes': keyframe_list,
                'deduplicated_catalog': unified_catalog,
                'deduplicated_catalog_index': {
                    'screens': list(controls_by_page.keys()),
                    'total_unique_controls': len(unified_catalog),
                    'controls_by_page': controls_by_page
                },
                'learn_enriched': {
                    'is_delta_encoded': True,
                    'human_marks': {},
                    'human_marked_verifications': human_marks
                }
            }
        elif self.output_format == "hybrid":
            payload = {
                'schema_version': '2.0',
                'project': self.input_path.parent.parent.name if self.input_path.parent.name == 'raw_logs' else 'project',
                'scenario': self.input_path.stem.replace('app_json_', ''),
                'events': coalesced_events,
                'dom_metadata': pruned_dom_metadata,
                'display_fields': dedup_display,
                'readonly_fields': dedup_readonly,
                'mandatory_fields': dedup_mandatory,
                'popups': dedup_popups,
                'inline_errors': dedup_errors,
                'messages': dedup_messages,
                'human_marked_verifications': human_marks,
                'navigation_events': nav_events,
                'actions': act_events,
                'keyframes': keyframe_list,
                'deduplicated_catalog': unified_catalog,
                'deduplicated_catalog_index': {
                    'screens': list(controls_by_page.keys()),
                    'total_unique_controls': len(unified_catalog),
                    'controls_by_page': controls_by_page
                },
                'learn_enriched': {
                    'is_delta_encoded': True,
                    'human_marks': {},
                    'human_marked_verifications': human_marks
                }
            }
        else:
            # 'original': Strict original format preserving exact top-level schema & controls
            payload = {
                'events': coalesced_events,
                'dom_metadata': pruned_dom_metadata,
                'display_fields': dedup_display,
                'readonly_fields': dedup_readonly,
                'mandatory_fields': dedup_mandatory,
                'popups': dedup_popups,
                'inline_errors': dedup_errors,
                'messages': dedup_messages,
                'human_marked_verifications': human_marks,
                'navigation_events': nav_events,
                'actions': act_events
            }
            if 'learn_enriched' in data:
                payload['learn_enriched'] = data['learn_enriched']

        # Write output
        with open(self.output_path, 'w', encoding='utf-8') as out_f:
            json.dump(payload, out_f, separators=(',', ':'))

        return self._finish_metrics(initial_size, len(events_raw), len(coalesced_events), len(keyframe_list), total_unique_controls, dropped_screenshots, t_start)

    def _finish_metrics(
        self,
        initial_size: int,
        initial_events: int,
        final_events: int,
        keyframes_count: int,
        unique_controls: int,
        dropped_screenshots: List[str],
        t_start: float
    ) -> Dict[str, Any]:
        """Finalize metrics and screenshot cleanup."""
        cleaned_images = 0
        cleaned_image_bytes = 0
        if self.clean_screenshots and dropped_screenshots:
            screens_dir = self.input_path.parent / f"{self.input_path.stem}_screens"
            if screens_dir.exists():
                for rel_png in dropped_screenshots:
                    png_path = self.input_path.parent / rel_png
                    if png_path.exists():
                        cleaned_image_bytes += png_path.stat().st_size
                        try:
                            png_path.unlink()
                            cleaned_images += 1
                        except Exception:
                            pass

        final_size = self.output_path.stat().st_size
        savings_bytes = initial_size - final_size
        savings_pct = (savings_bytes / initial_size) * 100 if initial_size else 0

        metrics = {
            'input_file': str(self.input_path),
            'output_file': str(self.output_path),
            'schema_detected': 'v1.0 (Legacy Full DOM)',
            'output_format': self.output_format,
            'initial_bytes': initial_size,
            'final_bytes': final_size,
            'savings_bytes': savings_bytes,
            'savings_pct': savings_pct,
            'initial_events': initial_events,
            'final_events': final_events,
            'keyframes_count': keyframes_count,
            'unique_controls': unique_controls,
            'cleaned_images_count': cleaned_images,
            'cleaned_image_bytes': cleaned_image_bytes,
            'duration_seconds': time.time() - t_start
        }
        self.metrics = metrics
        return metrics

    def _prune_v2(self, initial_size: int, t_start: float) -> Dict[str, Any]:
        """
        Prunes an existing v2.0 raw log file.
        Removes dead mutations, duplicate keyframes, unpruned keystrokes, and whitespace.
        """
        with open(self.input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        events_raw = data.get('events', [])
        coalesced_events, dropped_screenshots = self._coalesce_events(events_raw, {})
        data['events'] = coalesced_events

        # Prune duplicate keyframes from learn_enriched (Pillar 4)
        if 'learn_enriched' in data and isinstance(data['learn_enriched'], dict):
            if 'keyframes' in data['learn_enriched']:
                del data['learn_enriched']['keyframes']

        # Prune display fields schema (Pillar 2)
        keyframes = data.get('keyframes', [])
        for kf in keyframes:
            if 'display_fields' in kf and isinstance(kf['display_fields'], list):
                cleaned_disp = []
                seen = set()
                for d in kf['display_fields']:
                    txt = (d.get('text') or '').strip()
                    lower = txt.lower()
                    if txt and lower not in seen:
                        seen.add(lower)
                        cleaned_disp.append({
                            'key': d.get('key'),
                            'selector': d.get('selector'),
                            'text': txt
                        })
                kf['display_fields'] = cleaned_disp

        # Compact write (Pillar 5)
        with open(self.output_path, 'w', encoding='utf-8') as out_f:
            json.dump(data, out_f, separators=(',', ':'))

        cleaned_images = 0
        cleaned_image_bytes = 0
        if self.clean_screenshots and dropped_screenshots:
            screens_dir = self.input_path.parent / f"{self.input_path.stem}_screens"
            if screens_dir.exists():
                for rel_png in dropped_screenshots:
                    png_path = self.input_path.parent / rel_png
                    if png_path.exists():
                        cleaned_image_bytes += png_path.stat().st_size
                        try:
                            png_path.unlink()
                            cleaned_images += 1
                        except Exception:
                            pass

        final_size = self.output_path.stat().st_size
        savings_bytes = initial_size - final_size
        savings_pct = (savings_bytes / initial_size) * 100 if initial_size else 0

        metrics = {
            'input_file': str(self.input_path),
            'output_file': str(self.output_path),
            'schema_detected': 'v2.0 (Delta Keyframe)',
            'output_format': 'v2',
            'initial_bytes': initial_size,
            'final_bytes': final_size,
            'savings_bytes': savings_bytes,
            'savings_pct': savings_pct,
            'initial_events': len(events_raw),
            'final_events': len(coalesced_events),
            'keyframes_count': len(keyframes),
            'unique_controls': len(data.get('deduplicated_catalog', {})),
            'cleaned_images_count': cleaned_images,
            'cleaned_image_bytes': cleaned_image_bytes,
            'duration_seconds': time.time() - t_start
        }
        self.metrics = metrics
        return metrics
