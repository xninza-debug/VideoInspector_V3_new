import hashlib
import json
import os
import re
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit


class TimelineCollector:
    """Lossless session event store with 600 KB chunks and URL-scoped site files.

    Events that have a top-level page URL are stored under:
        sites/<host>/<page-url-folder>/events_XXXX.jsonl

    Events without page context (session/system events) remain in the session
    root as events_XXXX.jsonl. No event is dropped or aggregated.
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
        self.max_bytes = max(4096, int(chunk_cfg.get("max_bytes", 600 * 1024)))
        # 0 means byte-only chunking. This is the V18 default.
        self.max_events = max(0, int(chunk_cfg.get("max_events", 0)))

        self._lock = threading.RLock()
        self.sequence = 0
        self.count = 0
        self.root_count = 0
        self.root_bytes_total = 0
        self.type_counts = {}
        self.site_counts = {}

        # Root/system event stream.
        self.chunk_index = 0
        self.chunk_events = 0
        self.chunk_bytes = 0
        self.chunk_first_sequence = None
        self.chunk_last_sequence = None
        self.chunks = []
        self._fp = None
        self._current_path = None

        # URL-scoped event streams.
        self._page_fps = {}
        self._page_states = {}
        self._page_urls = {}
        self._site_paths = {}
        self._site_counts = {}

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
    def _page_url_from_data(data):
        if not isinstance(data, dict):
            return None
        # page_url is the top-level Page URL supplied by BrowserManager.
        # Event-time page_url_at_event is retained as a fallback for older data.
        for key in ("page_url", "page_url_at_event"):
            value = data.get(key)
            if isinstance(value, str) and "://" in value:
                return value
        return None

    @staticmethod
    def _site_from_data(data):
        page_url = TimelineCollector._page_url_from_data(data)
        if page_url:
            try:
                host = (urlsplit(page_url).hostname or "").lower()
                if host:
                    return host
            except Exception:
                pass
        return None

    @staticmethod
    def _safe_site_key(host):
        if not host:
            return "unknown_site"
        key = "".join(c if c.isalnum() or c in ".-_" else "_" for c in host)
        return key[:120] or "unknown_site"

    @staticmethod
    def _safe_page_key(page_url):
        """Create a readable, collision-resistant folder name for a page URL."""
        parsed = urlsplit(str(page_url or ""))
        path = unquote(parsed.path or "").strip("/")
        if not path:
            slug = "root"
        else:
            slug = re.sub(r"[^A-Za-z0-9._-]+", "_", path)
            slug = re.sub(r"_+", "_", slug).strip("._-") or "root"
        # Query strings can distinguish otherwise identical page paths. Keep the
        # exact URL in the manifest and use a short digest in the folder name.
        canonical = str(page_url)
        digest = hashlib.sha1(canonical.encode("utf-8", errors="replace")).hexdigest()[:10]
        return f"{slug[:80]}__{digest}"

    def _page_key(self, page_url):
        host = self._site_from_data({"page_url": page_url}) or "unknown_site"
        site_key = self._safe_site_key(host)
        page_folder = self._safe_page_key(page_url)
        return site_key, page_folder

    def _page_writer(self, page_url, event_bytes):
        site_key, page_folder = self._page_key(page_url)
        key = (site_key, page_folder)
        state = self._page_states.setdefault(key, {
            "index": 0,
            "events": 0,
            "bytes": 0,
            "paths": [],
            "chunks": [],
            "first_sequence": None,
            "last_sequence": None,
            "page_url": str(page_url),
            "site": site_key,
        })

        if key not in self._page_fps:
            page_dir = self.sites_dir / site_key / page_folder
            page_dir.mkdir(parents=True, exist_ok=True)
            state["index"] += 1
            path = page_dir / f"events_{state['index']:04d}.jsonl"
            self._page_fps[key] = path.open("a", encoding="utf-8")
            state["events"] = 0
            state["bytes"] = 0
            state["first_sequence"] = None
            state["last_sequence"] = None
            rel = str(path.relative_to(self.output_dir))
            state["paths"].append(rel)
            self._site_paths.setdefault(site_key, {}).setdefault(page_folder, []).append(rel)
            self._page_urls[key] = str(page_url)
        elif (
            state["events"]
            and (
                state["bytes"] + event_bytes > self.max_bytes
                or (self.max_events and state["events"] >= self.max_events)
            )
        ):
            self._finalize_page_chunk(key)
            fp = self._page_fps.pop(key)
            fp.flush()
            fp.close()
            page_dir = self.sites_dir / site_key / page_folder
            state["index"] += 1
            path = page_dir / f"events_{state['index']:04d}.jsonl"
            self._page_fps[key] = path.open("a", encoding="utf-8")
            state["events"] = 0
            state["bytes"] = 0
            state["first_sequence"] = None
            state["last_sequence"] = None
            rel = str(path.relative_to(self.output_dir))
            state["paths"].append(rel)
            self._site_paths.setdefault(site_key, {}).setdefault(page_folder, []).append(rel)
        return self._page_fps[key], key, state

    def _finalize_page_chunk(self, key):
        state = self._page_states.get(key)
        if not state or state["events"] == 0:
            return
        site_key, page_folder = key
        rel = state["paths"][-1]
        state["chunks"].append({
            "file": rel,
            "first_sequence": state["first_sequence"],
            "last_sequence": state["last_sequence"],
            "event_count": state["events"],
            "bytes": state["bytes"],
        })

    def _should_rotate(self, event_bytes):
        if not self.chunking_enabled or self.chunk_events == 0:
            return False
        return (
            self.chunk_bytes + event_bytes > self.max_bytes
            or (self.max_events and self.chunk_events >= self.max_events)
        )

    def emit(self, event_type, data=None, severity="INFO"):
        with self._lock:
            self.sequence += 1
            self.count += 1
            self.type_counts[event_type] = self.type_counts.get(event_type, 0) + 1
            payload = data if isinstance(data, dict) else {}
            page_url = self._page_url_from_data(payload)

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

            # Each raw event is written to exactly one authoritative stream:
            # page-attributed events go to the page folder; context-free
            # session/system events stay in the root stream. V18 wrote both,
            # which caused the recursive analyzer to count page events twice.
            if page_url:
                fp, key, state = self._page_writer(page_url, event_bytes)
                fp.write(line)
                fp.flush()
                state["events"] += 1
                state["bytes"] += event_bytes
                if state["first_sequence"] is None:
                    state["first_sequence"] = self.sequence
                state["last_sequence"] = self.sequence
                self._site_counts[key] = self._site_counts.get(key, 0) + 1
            else:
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
                self.root_count += 1
                self.root_bytes_total += event_bytes

            return event

    def stats_snapshot(self):
        """Return a lightweight, thread-safe snapshot for the live CMD display."""
        with self._lock:
            page_rows = []
            total_page_bytes = 0
            for (site, folder), state in self._page_states.items():
                completed_bytes = sum(int(c.get("bytes", 0)) for c in state["chunks"])
                current_bytes = int(state.get("bytes", 0))
                total_bytes = completed_bytes + current_bytes
                total_page_bytes += total_bytes
                page_rows.append({
                    "site": site,
                    "page_folder": folder,
                    "page_url": state.get("page_url"),
                    "events": int(self._site_counts.get((site, folder), 0)),
                    "bytes": total_bytes,
                })
            page_rows.sort(key=lambda row: row["bytes"], reverse=True)
            return {
                "event_count": self.count,
                "root_event_count": self.root_count,
                "page_event_count": sum(self._site_counts.values()),
                "event_type_counts": dict(self.type_counts),
                "root_bytes": self.root_bytes_total,
                "page_bytes": total_page_bytes,
                "total_bytes": self.root_bytes_total + total_page_bytes,
                "max_chunk_bytes": self.max_bytes,
                "pages": page_rows,
            }

    def _atomic_write_json(self, path, payload):
        path = Path(path)
        fd, tmp_name = tempfile.mkstemp(
            prefix=path.name + ".", suffix=".tmp", dir=str(path.parent)
        )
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
            for key, fp in list(self._page_fps.items()):
                try:
                    self._finalize_page_chunk(key)
                    fp.flush()
                    fp.close()
                except Exception as exc:
                    close_errors.append({
                        "site": key[0],
                        "page_folder": key[1],
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    })
            self._page_fps.clear()

            page_manifest = {}
            for key, state in self._page_states.items():
                site_key, page_folder = key
                page_manifest.setdefault(site_key, {})[page_folder] = {
                    "page_url": state["page_url"],
                    "chunks": state["paths"],
                    "chunk_details": state["chunks"],
                    "total_events": self._site_counts.get(key, 0),
                    "total_chunks": len(state["paths"]),
                    "max_bytes": self.max_bytes,
                    "max_events": self.max_events,
                }

            manifest = {
                "session_id": self.session_id,
                "lossless_raw_events": True,
                "aggregation_or_drop_in_raw_stream": False,
                "chunking_enabled": self.chunking_enabled,
                "max_bytes": self.max_bytes,
                "max_events": self.max_events,
                "chunk_size_policy": f"{self.max_bytes} byte limit; max_events disabled by default",
                "total_chunks": len(self.chunks),
                "total_events": self.count,
                "root_event_count": self.root_count,
                "page_attributed_event_count": sum(self._site_counts.values()),
                "root_stream_contains_page_event_copies": False,
                "site_page_event_files": self._site_paths,
                "site_page_event_chunks": page_manifest,
                "chunks": self.chunks,
                "storage_close_errors": close_errors,
                "storage_close_verified": not close_errors,
            }
            self._atomic_write_json(self.manifest_path, manifest)

            summary = {
                "session_id": self.session_id,
                "event_count": self.count,
                "root_event_count": self.root_count,
                "page_attributed_event_count": sum(self._site_counts.values()),
                "event_type_counts": self.type_counts,
                "site_event_counts": {
                    site: sum(self._site_counts.get(key, 0) for key in self._site_counts if key[0] == site)
                    for site in self._site_paths
                },
                "site_page_count": sum(len(pages) for pages in self._site_paths.values()),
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
                    "page_scoped": True,
                },
            }
            self._atomic_write_json(self.summary_path, summary)
