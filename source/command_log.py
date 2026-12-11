from __future__ import annotations

import io
import json
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit


class _Tee(io.TextIOBase):
    def __init__(self, console, file_obj):
        self.console = console
        self.file_obj = file_obj

    @property
    def encoding(self):
        return getattr(self.console, "encoding", "utf-8")

    def write(self, value):
        if value is None:
            return 0
        self.console.write(value)
        self.file_obj.write(value)
        return len(value)

    def flush(self):
        # Interpreter shutdown may flush redirected streams after the console
        # or mirrored file has already been closed. Treat that as a harmless
        # teardown race instead of emitting "Exception ignored" tracebacks.
        try:
            if not getattr(self.console, "closed", False):
                self.console.flush()
        except (ValueError, OSError):
            pass
        try:
            if not self.file_obj.closed:
                self.file_obj.flush()
        except (ValueError, OSError):
            pass

    def isatty(self):
        return bool(getattr(self.console, "isatty", lambda: False)())

    def fileno(self):
        return self.console.fileno()


class CommandLog:
    """Mirror V3 console output to results and rename with observed source sites."""

    def __init__(self, results_dir: Path, started_at=None, filename_prefix="cmd 분석 결과값"):
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        self.started_at = started_at or datetime.now()
        self.filename_prefix = str(filename_prefix)
        self.temp_path = self.results_dir / f".cmd_log_{self.started_at.strftime('%y%m%d_%H%M%S')}.tmp"
        self.file_obj = self.temp_path.open("w", encoding="utf-8", buffering=1)
        self.old_stdout, self.old_stderr = sys.stdout, sys.stderr
        self.tee_stdout = _Tee(self.old_stdout, self.file_obj)
        self.tee_stderr = _Tee(self.old_stderr, self.file_obj)
        sys.stdout, sys.stderr = self.tee_stdout, self.tee_stderr
        self.closed = False

    @staticmethod
    def _host(value):
        try:
            parsed = urlsplit(str(value or ""))
            host = (parsed.hostname or "").lower()
            if not host or parsed.scheme not in {"http", "https"}:
                return None
            if host in {"localhost", "127.0.0.1"}:
                return None
            return host[4:] if host.startswith("www.") else host
        except Exception:
            return None

    @classmethod
    def sites_from_session(cls, session_dir: Path | None):
        hosts = set()
        if not session_dir or not Path(session_dir).exists():
            return []
        root = Path(session_dir)
        # Timeline writes authoritative page-at-event data into page-scoped JSONL.
        for path in root.rglob("*.jsonl"):
            try:
                with path.open("r", encoding="utf-8") as stream:
                    for line in stream:
                        try:
                            event = json.loads(line)
                        except json.JSONDecodeError:
                            continue
                        data = event.get("data", {}) if isinstance(event, dict) else {}
                        if not isinstance(data, dict):
                            continue
                        for key in ("page_url_at_event", "page_url", "opener_url"):
                            host = cls._host(data.get(key))
                            if host:
                                hosts.add(host)
            except OSError:
                continue
        # Fallback to the analysis' site inventory when JSONL did not contain page events.
        if not hosts:
            for path in (root / "analysis" / "media_analysis.json", root / "analysis" / "summary.json", root / "summary.json"):
                if not path.exists():
                    continue
                try:
                    data = json.loads(path.read_text(encoding="utf-8"))
                except Exception:
                    continue
                sites = data.get("sites", []) if isinstance(data, dict) else []
                for site in sites:
                    if isinstance(site, str):
                        host = cls._host("https://" + site)
                    elif isinstance(site, dict):
                        host = cls._host(site.get("url") or site.get("site") or site.get("host"))
                    else:
                        host = None
                    if host:
                        hosts.add(host)
        return sorted(hosts)

    def finalize(self, session_dir: Path | None = None):
        if self.closed:
            return None
        self.closed = True
        try:
            sys.stdout.flush()
            sys.stderr.flush()
        finally:
            sys.stdout, sys.stderr = self.old_stdout, self.old_stderr
            self.file_obj.flush()
            self.file_obj.close()
        if isinstance(session_dir, (list, tuple, set)):
            sites = sorted({host for item in session_dir for host in self.sites_from_session(item)})
        else:
            sites = self.sites_from_session(session_dir)
        site_label = "_".join(sites) if sites else "unknown"
        site_label = site_label.replace("/", "_").replace("\\", "_")[:180]
        stamp = self.started_at.strftime("%y%m%d_%H%M")
        final_path = self.results_dir / f"{self.filename_prefix} {stamp}_{site_label}.txt"
        suffix = 2
        while final_path.exists():
            final_path = self.results_dir / f"{self.filename_prefix} {stamp}_{site_label}_{suffix}.txt"
            suffix += 1
        self.temp_path.replace(final_path)
        return final_path
