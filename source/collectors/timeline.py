import json
import os
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


class TimelineCollector:
    """Lossless session event store with chunking and optional per-site copies.

    Chunking never drops or aggregates raw events. Every emitted event is written
    to the session JSONL stream before the call returns.
    """

    def __init__(self, session_id, output_dir: Path, config=None):
        self.session_id = session_id
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.sites_dir = self.output_dir / "sites"
        self.sites_dir.mkdir(exist_ok=True)
        self.summary_path = self.output_dir / "summary.json"
        self.manifest_path = self.output_dir / "events_manifest.json"

        cfg = config or {}
        chunk_cfg = cfg.get("event_chunking", {}) if isinstance(cfg, dict) else {}
        self.chunking_enabled = bool(chunk_cfg.get("enabled", True))
        self.max_bytes = max(4096, int(chunk_cfg.get("max_bytes", 131072)))
        self.max_events = max(1, int(chunk_cfg.get("max_events", 300)))

        self._lock = threading.RLock()
        self.sequence = 0
        self.count = 0
        self.type_counts = {}
        self.site_counts = {}
        self.chunk_index = 0
        self.chunk_events = 0
        self.chunk_bytes = 0
        self.chunk_first_sequence = None
        self.chunk_last_sequence = None
        self.chunks = []
        self._fp = None
        self._current_path = None
        self._site_fps = {}
        self._site_paths = {}
        self._site_chunks = {}
        self._open_next_chunk()
        self.emit("SESSION_START", {"started_at": self.now()})

    @staticmethod
    def now():
        return datetime.now(timezone.utc).isoformat()

    def _open_next_chunk(self):
        if self._fp is not None:
            self._fp.flush()
            self._fp.close()
        self.chunk_index += 1
        path = self.output_dir / f"events_{self.chunk_index:04d}.jsonl"
        self._fp = path.open("a", encoding="utf-8")
        self.chunk_events = 0
        self.chunk_bytes = 0
        self.chunk_first_sequence = None
        self.chunk_last_sequence = None
        self._current_path = path

    def _finalize_current_chunk(self):
        if self._fp is None or self.chunk_events == 0:
            return
        self._fp.flush()
        self.chunks.append({
            "file": self._current_path.name,
            "first_sequence": self.chunk_first_sequence,
            "last_sequence": self.chunk_last_sequence,
            "event_count": self.chunk_events,
            "bytes": self.chunk_bytes,
        })

    @staticmethod
    def _site_from_data(data):
        if not isinstance(data, dict):
            return None
        for key in ("site_url", "page_url", "frame_url", "url", "request_url"):
            value = data.get(key)
            if value and isinstance(value, str) and "://" in value:
                try:
                    host = (urlsplit(value).hostname or "").lower()
                    if host:
                        return host
                except Exception:
                    pass
        return None

    @staticmethod
    def _safe_site_key(host):
        if not host:
            return "unknown_site"
        key = "".join(c if c.isalnum() or c in "._-" else "_" for c in host)
        return key[:120] or "unknown_site"

    def _site_writer(self, host, event_bytes):
        key = self._safe_site_key(host)
        state = self._site_chunks.setdefault(key, {
            "index": 0, "events": 0, "bytes": 0, "paths": [],
            "first_sequence": None, "last_sequence": None,
        })
        if key not in self._site_fps:
            site_dir = self.sites_dir / key
            site_dir.mkdir(parents=True, exist_ok=True)
            state["index"] += 1
            path = site_dir / f"events_{state['index']:04d}.jsonl"
            self._site_fps[key] = path.open("a", encoding="utf-8")
            state["events"] = 0
            state["bytes"] = 0
            state["first_sequence"] = None
            state["last_sequence"] = None
            rel = str(path.relative_to(self.output_dir))
            state["paths"].append(rel)
            self._site_paths.setdefault(key, []).append(rel)
        elif state["events"] and (state["bytes"] + event_bytes > self.max_bytes or state["events"] >= self.max_events):
            fp = self._site_fps.pop(key)
            fp.flush(); fp.close()
            state["index"] += 1
            site_dir = self.sites_dir / key
            path = site_dir / f"events_{state['index']:04d}.jsonl"
            self._site_fps[key] = path.open("a", encoding="utf-8")
            state["events"] = 0
            state["bytes"] = 0
            state["first_sequence"] = None
            state["last_sequence"] = None
            rel = str(path.relative_to(self.output_dir))
            state["paths"].append(rel)
            self._site_paths.setdefault(key, []).append(rel)
        return self._site_fps[key], key, state

    def _should_rotate(self, event_bytes):
        if not self.chunking_enabled or self.chunk_events == 0:
            return False
        return (
            self.chunk_bytes + event_bytes > self.max_bytes
            or self.chunk_events >= self.max_events
        )

    def emit(self, event_type, data=None, severity="INFO"):
        with self._lock:
            self.sequence += 1
            self.count += 1
            self.type_counts[event_type] = self.type_counts.get(event_type, 0) + 1
            payload = data if isinstance(data, dict) else {}
            site_host = self._site_from_data(payload)

            event = {
                "sequence": self.sequence,
                "timestamp": self.now(),
                "session_id": self.session_id,
                "severity": severity,
                "event_type": event_type,
                "data": payload,
            }
            line = json.dumps(
                event, ensure_ascii=False, default=str, separators=(",", ":")
            ) + "\n"
            event_bytes = len(line.encode("utf-8"))

            if self._should_rotate(event_bytes):
                self._finalize_current_chunk()
                self._open_next_chunk()

            if self.chunk_first_sequence is None:
                self.chunk_first_sequence = self.sequence
            self.chunk_last_sequence = self.sequence
            self._fp.write(line)
            self._fp.flush()
            self.chunk_events += 1
            self.chunk_bytes += event_bytes

            if site_host:
                fp, key, state = self._site_writer(site_host, event_bytes)
                fp.write(line)
                fp.flush()
                state["events"] += 1
                state["bytes"] += event_bytes
                state["first_sequence"] = state["first_sequence"] if state["first_sequence"] is not None else self.sequence
                state["last_sequence"] = self.sequence
                self.site_counts[key] = self.site_counts.get(key, 0) + 1

            return event

    def _atomic_write_json(self, path, payload):
        path = Path(path)
        fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fp:
                json.dump(payload, fp, ensure_ascii=False, indent=2)
                fp.flush()
                os.fsync(fp.fileno())
            os.replace(tmp_name, path)
        finally:
            try:
                os.unlink(tmp_name)
            except FileNotFoundError:
                pass

    def close(self):
        with self._lock:
            self._finalize_current_chunk()
            if self._fp is not None:
                self._fp.flush()
                self._fp.close()
                self._fp = None
            close_errors = []
            for key, fp in list(self._site_fps.items()):
                try:
                    fp.flush()
                    fp.close()
                except Exception as exc:
                    close_errors.append({"site": key, "error_type": type(exc).__name__, "error": str(exc)})
            self._site_fps.clear()

            site_manifest = {}
            for key, state in self._site_chunks.items():
                site_manifest[key] = {
                    "chunks": state["paths"],
                    "total_events": self.site_counts.get(key, 0),
                    "total_chunks": len(state["paths"]),
                    "max_bytes": self.max_bytes,
                }

            manifest = {
                "session_id": self.session_id,
                "lossless_raw_events": True,
                "aggregation_or_drop_in_raw_stream": False,
                "chunking_enabled": self.chunking_enabled,
                "max_bytes": self.max_bytes,
                "max_events": self.max_events,
                "total_chunks": len(self.chunks),
                "total_events": self.count,
                "site_event_files": self._site_paths,
                "site_event_chunks": site_manifest,
                "chunks": self.chunks,
            }
            manifest["storage_close_errors"] = close_errors
            manifest["storage_close_verified"] = not close_errors
            self._atomic_write_json(self.manifest_path, manifest)
            summary = {
                "session_id": self.session_id,
                "event_count": self.count,
                "event_type_counts": self.type_counts,
                "site_event_counts": self.site_counts,
                "closed_at": self.now(),
                "flush_completed": not close_errors,
                "storage_close_errors": close_errors,
                "event_storage": {
                    "format": "JSONL chunks",
                    "manifest": self.manifest_path.name,
                    "total_chunks": len(self.chunks),
                    "max_bytes": self.max_bytes,
                    "max_events": self.max_events,
                    "raw_events_lossless": True,
                },
            }
            self._atomic_write_json(self.summary_path, summary)
