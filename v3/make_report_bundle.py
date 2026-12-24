#!/usr/bin/env python3
"""make_report_bundle.py -- pack only the evidence needed to diagnose a run into one small zip.

Read-only: never modifies results/downloads. Typical size: 0.3-1.5 MB instead of hundreds of MB.

What is included (per selected analysis session)
  * run status / summaries / analysis verdict files            (small JSON, URLs masked)
  * candidate pipeline audit, menu55 report, issue summary
  * network events reduced to what matters (media/manifest/key/XHR/fetch requests+responses,
    player state, frame navigation) -- same event format, so the tools can re-read the bundle
  * downloads/<session>/**/download_result.json (segment_log reduced to counts)
  * downloads/_reports/* (newest), console logs (tail), launcher child logs (tail)

What is never included
  * downloaded videos, *.ts/*.mp4/*.bin segments, session.har, report.html, thumbnails
  * cookies / Authorization values, request bodies, key bytes

Masking: JWT-like path segments -> <token:hash>, every query VALUE -> <v> (names are kept),
manifest bodies are re-encoded after the same masking. --mask-titles also hides page titles.

Usage (from the project folder):
    python make_report_bundle.py                 # newest 2 sessions
    python make_report_bundle.py --last 1
    python make_report_bundle.py --site tvroom   # newest sessions whose site folder contains 'tvroom'
    python make_report_bundle.py --session analysis_20261221_162225_0270974d
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import sys
import zipfile
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl

MAX_FILE_BYTES = 2_000_000
# JWT (3 parts) and JWE (5 parts) always start with a base64url JSON header: eyJ...
JWT_ANY = re.compile(r"eyJ[A-Za-z0-9_-]{6,}(?:\.[A-Za-z0-9_-]*){1,5}")
TOKEN_SEG = re.compile(r"^[A-Za-z0-9_-]{8,}(?:\.[A-Za-z0-9_-]{4,}){2,}(?:\.(?:m3u8|txt|key|bin))?$")
URL_RE = re.compile(r"https?://[^\s\"'<>\\)]+")

SESSION_FILES = ("analysis_run_status.json", "summary.json", "shutdown_report.json", "module_run_manifest.json",
                 "session_manifest.json", "environment.json", "events_manifest.json")
ANALYSIS_FILES = ("media_analysis.json", "candidate_pipeline_audit.json", "menu55_auto_download.json",
                  "analysis_status.json", "collection_audit.json", "site_media_matrix.json", "relationships.json",
                  "player_source_trace.json", "episode_media_scan.json", "download_diagnostics.json", "report.md",
                  "issues/issues_summary.json", "issues/issues.jsonl")
KEEP_EVENT_PREFIXES = ("KEY_", "MANIFEST_", "MEDIA_", "FRAME_", "NETWORK_REQUEST_FAILED", "PAGE_NAVIGATED", "TAB_")
SKIP_RESOURCE_TYPES = {"image", "font", "stylesheet", "script", "ping", "texttrack", "manifest", "other_static"}
HEADER_KEEP = ("accept", "referer", "origin", "user-agent", "range", "accept-language",
               "content-type", "content-length", "content-range", "content-encoding", "cache-control",
               "access-control-allow-origin", "server", "date", "vary", "expires")


# ------------------------------------------------------------------ masking
def mask_path(path: str) -> str:
    out = []
    for seg in path.split("/"):
        if TOKEN_SEG.match(seg) or (len(seg) >= 48 and re.fullmatch(r"[A-Za-z0-9_-]+", seg)):
            out.append("<token:" + hashlib.sha256(seg.encode()).hexdigest()[:8] + ">")
        else:
            out.append(seg)
    return "/".join(out)


def mask_url(url: str) -> str:
    try:
        p = urlsplit(url)
        if not p.scheme or not p.netloc:
            return url
        query = "&".join(f"{k}=<v>" for k, _ in parse_qsl(p.query, keep_blank_values=True))
        return JWT_ANY.sub(_token_tag, urlunsplit((p.scheme, p.netloc, mask_path(p.path), query, "")))
    except Exception:
        return url


def _token_tag(m) -> str:
    return "<token:" + hashlib.sha256(m.group(0).encode()).hexdigest()[:8] + ">"


def mask_text(text: str) -> str:
    # URLs first (their query values and path tokens), THEN bare tokens anywhere (file names, logs,
    # markdown). The other order truncates the URL match at the '<' of an already-masked token.
    text = URL_RE.sub(lambda m: mask_url(m.group(0)), text)
    return JWT_ANY.sub(_token_tag, text)


def mask_obj(obj, mask_titles=False):
    if isinstance(obj, str):
        return mask_text(obj)
    if isinstance(obj, list):
        return [mask_obj(x, mask_titles) for x in obj]
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            lk = str(k).lower()
            if lk in ("cookie", "set-cookie", "authorization", "proxy-authorization"):
                out[k] = "<removed>"
            elif mask_titles and "title" in lk and isinstance(v, str):
                out[k] = "TITLE"
            else:
                out[k] = mask_obj(v, mask_titles)
        return out
    return obj


# ------------------------------------------------------------------ event reduction
def slim_headers(headers):
    if not isinstance(headers, dict):
        return None
    out = {}
    for k, v in headers.items():
        lk = str(k).lower()
        if lk in ("cookie", "set-cookie"):
            out[lk + "_present"] = True
        elif lk in HEADER_KEEP:
            out[lk] = mask_text(str(v))[:300]
    return out


def slim_event(event, mask_titles):
    typ = str(event.get("event_type") or "")
    data = event.get("data") if isinstance(event.get("data"), dict) else {}
    out = {"event_type": typ, "sequence": event.get("sequence"), "timestamp": event.get("timestamp")}
    if typ in ("NETWORK_REQUEST", "NETWORK_RESPONSE", "NETWORK_REQUEST_FAILED"):
        rtype = str(data.get("resource_type") or "").lower()
        hint = str(data.get("request_class_hint") or data.get("response_class_hint") or "")
        interesting = (rtype in ("media", "xhr", "fetch", "document", "websocket", "eventsource", "")
                       or data.get("key_resource_candidate") or hint not in ("", "UNCLASSIFIED_REQUEST"))
        if rtype in SKIP_RESOURCE_TYPES and not data.get("key_resource_candidate"):
            interesting = False
        if not interesting:
            return None
        keep = {}
        for k in ("request_id", "method", "status", "resource_type", "content_type", "content_length", "content_range",
                  "frame_id", "parent_frame_id", "request_class_hint", "response_class_hint", "key_resource_candidate",
                  "key_material_captured", "failure_text", "error_text", "is_navigation_request"):
            if data.get(k) not in (None, ""):
                keep[k] = data[k]
        for k in ("url", "frame_url_at_event", "page_url_at_event"):
            if data.get(k):
                keep[k] = mask_url(str(data[k]))
        if not mask_titles and data.get("page_title_at_event"):
            keep["page_title_at_event"] = data["page_title_at_event"]
        headers = slim_headers(data.get("headers"))
        if headers is not None:
            keep["headers"] = headers
        body = data.get("manifest_body_base64")
        if body and len(body) <= 60_000:
            try:
                text = base64.b64decode(body).decode("utf-8", "replace")
                if text.lstrip("\ufeff \r\n\t").startswith("#EXTM3U"):
                    keep["manifest_body_base64"] = base64.b64encode(mask_text(text).encode()).decode()
                    keep["manifest_body_masked"] = True
            except Exception:
                pass
        out["data"] = mask_obj(keep, mask_titles)
        return out
    if typ.startswith(KEEP_EVENT_PREFIXES) and typ != "NETWORK_REQUEST_FINISHED":
        out["data"] = mask_obj({k: v for k, v in data.items()
                                if isinstance(v, (str, int, float, bool)) or v is None}, mask_titles)
        return out
    return None


def reduce_events(session: Path, mask_titles: bool):
    files = sorted((session / "sites").rglob("events_*.jsonl")) or sorted(session.glob("events_*.jsonl"))
    rows, seen = [], set()
    player = {}
    for f in files:
        with f.open("r", encoding="utf-8", errors="replace") as stream:
            for line in stream:
                if not line.strip():
                    continue
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                typ = str(event.get("event_type") or "")
                data = event.get("data") if isinstance(event.get("data"), dict) else {}
                if typ in ("PLAYER_PLAYING", "PLAYER_OBSERVATION", "PLAYER_STATE"):
                    fid = data.get("frame_id")
                    rec = player.setdefault((typ, fid), {"first": event, "best": event})
                    if (data.get("duration") or 0) > ((rec["best"].get("data") or {}).get("duration") or 0):
                        rec["best"] = event
                    rec["last"] = event
                    continue
                slim = slim_event(event, mask_titles)
                if slim is None:
                    continue
                key = (slim["event_type"], slim.get("sequence"), (slim.get("data") or {}).get("request_id"))
                if key in seen:
                    continue
                seen.add(key)
                rows.append(slim)
    for (typ, fid), rec in player.items():
        for name in ("first", "best", "last"):
            e = rec[name]
            d = e.get("data") or {}
            keep = {k: d.get(k) for k in ("frame_id", "currentTime", "duration", "paused", "readyState", "ended", "error",
                                          "playbackRate", "muted", "videoWidth", "videoHeight", "dropped_video_frames",
                                          "total_video_frames", "corrupted_video_frames") if d.get(k) is not None}
            if isinstance(d.get("src"), str):
                keep["src_kind"] = d["src"].split(":", 1)[0] if ":" in d["src"] else "relative"
            rows.append({"event_type": typ, "sequence": e.get("sequence"), "timestamp": e.get("timestamp"), "data": keep})
    rows.sort(key=lambda r: (r.get("sequence") is None, r.get("sequence") or 0))
    return rows


# ------------------------------------------------------------------ packing
class Bundle:
    def __init__(self, path: Path):
        self.zip = zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9)
        self.index, self.skipped = [], []

    def add_text(self, name: str, text: str, note=""):
        self.zip.writestr(name.replace("\\", "/"), text)
        self.index.append({"path": name, "bytes": len(text.encode("utf-8")), "note": note})

    def add_file(self, src: Path, name: str, mask_titles: bool, tail_lines: int = 0):
        try:
            if src.stat().st_size > MAX_FILE_BYTES:
                self.skipped.append({"path": str(src), "reason": "larger than 2 MB"})
                return
            raw = src.read_bytes().decode("utf-8", "replace")
        except OSError as exc:
            self.skipped.append({"path": str(src), "reason": str(exc)})
            return
        if tail_lines and src.suffix != ".json":        # never cut JSON: it must stay parseable for masking
            raw = "\n".join(raw.splitlines()[-tail_lines:])
        if src.suffix == ".json":
            try:
                data = json.loads(raw)
                if isinstance(data, dict) and isinstance(data.get("result"), dict) and "segment_log" in data["result"]:
                    seg = data["result"].pop("segment_log")
                    data["result"]["segment_log_summary"] = {"entries": len(seg), "first": seg[:2], "last": seg[-2:]}
                raw = json.dumps(mask_obj(data, mask_titles), ensure_ascii=False, indent=1)
            except json.JSONDecodeError:
                raw = mask_text(raw)
        else:
            raw = mask_text(raw)
        self.add_text(name, raw)

    def close(self, meta):
        self.add_text("BUNDLE_INDEX.json", json.dumps({**meta, "files": self.index, "skipped": self.skipped},
                                                       ensure_ascii=False, indent=1))
        self.zip.close()


def pick_sessions(root: Path, args):
    results = root / "results"
    sessions = sorted([p for p in results.glob("analysis_*") if p.is_dir()], key=lambda p: p.stat().st_mtime, reverse=True)
    if args.session:
        return [p for p in sessions if p.name in args.session]
    if args.site:
        key = args.site.lower()
        sessions = [p for p in sessions if any(key in s.name.lower() for s in (p / "sites").glob("*"))]
    return sessions[: args.last]


def newest(paths, n):
    return sorted(paths, key=lambda p: p.stat().st_mtime, reverse=True)[:n]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Pack a small diagnostic bundle (read-only).")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent), help="project folder (default: this folder)")
    ap.add_argument("--last", type=int, default=2, help="newest N sessions (default 2)")
    ap.add_argument("--site", help="only sessions whose site folder name contains this text")
    ap.add_argument("--session", action="append", help="explicit session folder name (repeatable)")
    ap.add_argument("--mask-titles", action="store_true", help="hide page/video titles")
    ap.add_argument("--out", help="output zip path")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    sessions = pick_sessions(root, args)
    if not sessions:
        print(f"[ERROR] No analysis sessions found under {root / 'results'}")
        return 2
    out = Path(args.out) if args.out else root / f"report_bundle_{datetime.now():%Y%m%d_%H%M%S}.zip"
    bundle = Bundle(out)
    version = ""
    vf = root / "VERSION.txt"
    if vf.exists():
        version = vf.read_text(encoding="utf-8", errors="replace").splitlines()[0]
    for session in sessions:
        base = f"{session.name}"
        for name in SESSION_FILES:
            if (session / name).is_file():
                bundle.add_file(session / name, f"{base}/{name}", args.mask_titles)
        for name in ANALYSIS_FILES:
            f = session / "analysis" / name
            if f.is_file():
                bundle.add_file(f, f"{base}/analysis/{name}", args.mask_titles)
        dl = session / "download"
        if dl.is_dir():
            for f in sorted(dl.glob("*.json"))[:8]:
                bundle.add_file(f, f"{base}/download/{f.name}", args.mask_titles)
        events = reduce_events(session, args.mask_titles)
        site_dir = next(iter(sorted((session / "sites").glob("*"))), None)
        bundle.add_text(f"{base}/sites/{site_dir.name if site_dir else 'unknown'}/events_0001.jsonl",
                        "\n".join(json.dumps(e, ensure_ascii=False) for e in events) + "\n",
                        note=f"reduced from raw events: {len(events)} kept")
        for f in sorted((root / "downloads" / session.name).rglob("download_result.json")):
            bundle.add_file(f, f"downloads/{session.name}/{f.relative_to(root / 'downloads' / session.name).as_posix()}",
                            args.mask_titles)
    reports = root / "downloads" / "_reports"
    if reports.is_dir():
        for f in newest([p for p in reports.iterdir() if p.is_file()], 4):
            bundle.add_file(f, f"downloads/_reports/{f.name}", args.mask_titles, tail_lines=400)
    for f in newest(list((root / "results").glob("*.txt")), 2):
        bundle.add_file(f, f"console/{f.name}", args.mask_titles, tail_lines=500)
    logs = root / "logs" / "launcher"
    if logs.is_dir():
        for f in newest(list(logs.glob("child_*.log")), 4):
            bundle.add_file(f, f"logs/{f.name}", args.mask_titles, tail_lines=300)
    if vf.exists():
        bundle.add_file(vf, "VERSION.txt", False)
    bundle.close({"created": datetime.now().isoformat(timespec="seconds"), "version_line": version,
                  "sessions": [s.name for s in sessions], "masking": {"jwt_path_segments": True, "query_values": True,
                                                                     "cookies_removed": True,
                                                                     "titles_masked": bool(args.mask_titles)}})
    size = out.stat().st_size
    print(f"[OK] {out}  ({size / 1024:.0f} KB)")
    print("     sessions: " + ", ".join(s.name for s in sessions))
    print("     이 파일 하나만 올려 주세요. 영상/세그먼트/쿠키/토큰 값은 포함되지 않습니다.")
    if size > 8_000_000:
        print("[WARN] 8 MB를 넘습니다. --last 1 로 줄여 보세요.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
