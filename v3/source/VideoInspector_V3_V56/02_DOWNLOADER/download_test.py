from __future__ import annotations

import json
import hashlib
import mimetypes
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
import re
import sys
import shutil
import subprocess
import time
import uuid
from datetime import datetime, timezone
import urllib.error
import urllib.request
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SHARED_PYTHON = PROJECT_ROOT / "04_SHARED" / "python"
ANALYZER_ROOT = PROJECT_ROOT / "01_ANALYZER"
for _path in (SHARED_PYTHON, ANALYZER_ROOT):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))
from urllib.parse import urlparse, unquote, urlsplit, urlunsplit

from command_log import CommandLog
from request_context_audit import summarize_headers, compare_context_summaries


# ============================================================
# VideoInspector V3 - Download Test V7
#
# Current project layout:
#   G:\VideoInspector_V3
#     ├─ download_test.py
#     └─ results\
#
# This program is intentionally separate from main.py.
# It uses the latest analysis/media_analysis.json and performs
# a conservative real-download test for one user-selected URL.
#
# Direct HTTP/DASH requests do not replay browser Cookie/Authorization values.
# HLS may use request-scope-matched Chrome Beta cookies in memory only.
# No VPN/proxy control or access-control bypass is performed.
# ============================================================

RESULTS_ROOT = PROJECT_ROOT / "results"
DOWNLOADS_ROOT = PROJECT_ROOT / "downloads"
DOWNLOAD_RUNS_ROOT = RESULTS_ROOT / "DOWNLOADER"

DIRECT_STATUSES = {
    "STRONG_DIRECT_CANDIDATE",
    "DIRECT_CANDIDATE",
}

MEDIA_CATEGORIES = {
    "MEDIA_FILE",
    "MEDIA_DATA",
    "MEDIA_MANIFEST",
    "MEDIA_SEGMENT",
}

VIDEO_MIME_PREFIXES = (
    "video/",
)

HLS_MIMES = {
    "application/vnd.apple.mpegurl",
    "application/x-mpegurl",
    "audio/mpegurl",
    "audio/x-mpegurl",
}

PLAYER_ASSET_HOSTS = {
    "cdn.plyr.io",
}

PLAYER_ASSET_NAMES = {
    "blank.mp4",
}

MAX_DISPLAY_CANDIDATES = 200
MAX_PARALLEL_RANGES = 8
DOWNLOAD_CHUNK_SIZE = 1024 * 1024
DOWNLOAD_SOCKET_TIMEOUT = 12
_CANCEL_EVENT = threading.Event()
_PROGRESS_LOCK = threading.Lock()


class DownloadCancelled(Exception):
    pass


def _check_cancelled():
    if _CANCEL_EVENT.is_set():
        raise DownloadCancelled("사용자가 다운로드 중단을 요청했습니다.")


def _progress_reset(label, total=None):
    with _PROGRESS_LOCK:
        _progress_reset.state = {"label": label, "total": total, "bytes": 0,
                                 "started": time.monotonic(), "last": 0.0}


def _progress_add(amount, total=None, label="TRANSFER"):
    with _PROGRESS_LOCK:
        st = getattr(_progress_reset, "state", None)
        if st is None:
            st = {"label": label, "total": total, "bytes": 0,
                  "started": time.monotonic(), "last": 0.0}
            _progress_reset.state = st
        st["bytes"] += amount
        if total is not None:
            st["total"] = total
        now = time.monotonic()
        if now - st["last"] >= 1:
            expected = st["total"]
            pct = f"{st['bytes'] * 100 / expected:.1f}%" if expected else "N/A"
            total_text = f"/{expected:,}" if expected else ""
            speed = st["bytes"] / max(now - st["started"], .001)
            print(f"\\r[{label}] {pct} | {st['bytes']:,}{total_text} bytes | {speed:,.0f} B/s", end="", flush=True)
            st["last"] = now


def _progress_finish():
    with _PROGRESS_LOCK:
        st = getattr(_progress_reset, "state", None)
        if st:
            expected = st["total"]
            pct = f"{st['bytes'] * 100 / expected:.1f}%" if expected else "N/A"
            print(f"\\r[TRANSFER] {pct} | {st['bytes']:,} bytes" + " " * 24)
        _progress_reset.state = None


def safe_text(value, default=""):
    if value is None:
        return default
    return str(value).strip()


def safe_int(value, default=None):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def is_http_url(value):
    return isinstance(value, str) and value.lower().startswith(("http://", "https://"))


def host_from_url(url):
    try:
        return (urlparse(url).hostname or "").lower()
    except Exception:
        return ""


def filename_from_url(url):
    try:
        name = Path(unquote(urlparse(url).path)).name
        return name or "download.bin"
    except Exception:
        return "download.bin"


def normalize_mime(value):
    return safe_text(value).split(";", 1)[0].strip().lower()


def get_extension(url, mime):
    mime = normalize_mime(mime)
    mapping = {
        "video/mp4": "mp4",
        "video/webm": "webm",
        "video/x-matroska": "mkv",
        "video/mpeg": "mpeg",
        "video/mp2t": "ts",
        "application/vnd.apple.mpegurl": "m3u8",
        "application/x-mpegurl": "m3u8",
        "audio/mpegurl": "m3u8",
        "audio/x-mpegurl": "m3u8",
    }
    if mime in mapping:
        return mapping[mime]
    try:
        suffix = Path(unquote(urlparse(url).path)).suffix.lower().lstrip(".")
        if suffix and len(suffix) <= 8:
            return suffix
    except Exception:
        pass
    return "bin"


def is_hls_candidate(candidate):
    mime = normalize_mime(candidate.get("mime"))
    url = safe_text(candidate.get("url")).lower()
    return mime in HLS_MIMES or ".m3u8" in url


def is_ts_candidate(candidate):
    mime = normalize_mime(candidate.get("mime"))
    url = safe_text(candidate.get("url")).lower()
    return mime == "video/mp2t" or re.search(r"\.ts(?:$|[?#])", url) is not None


def is_mp4_candidate(candidate):
    mime = normalize_mime(candidate.get("mime"))
    url = safe_text(candidate.get("url")).lower()
    return mime == "video/mp4" or re.search(r"\.mp4(?:$|[?#])", url) is not None


def is_player_asset(candidate):
    url = safe_text(candidate.get("url"))
    host = host_from_url(url)
    name = filename_from_url(url).lower()

    if host in PLAYER_ASSET_HOSTS:
        return True
    if name in PLAYER_ASSET_NAMES:
        return True
    if "blank.mp4" in url.lower():
        return True
    return False


def candidate_kind(candidate):
    if is_player_asset(candidate):
        return "PLAYER_ASSET"
    if "dash+xml" in normalize_mime(candidate.get("mime")) or ".mpd" in safe_text(candidate.get("url")).lower():
        return "DASH_MANIFEST"
    if is_hls_candidate(candidate):
        return "HLS_MANIFEST"
    if is_ts_candidate(candidate):
        return "HLS_SEGMENT"
    if is_mp4_candidate(candidate):
        return "DIRECT_MP4"
    mime = normalize_mime(candidate.get("mime"))
    if mime.startswith("video/"):
        return "OTHER_VIDEO"
    return "OTHER_MEDIA"


def kind_label(kind):
    return {
        "DIRECT_MP4": "★★★ 실제 MP4 후보",
        "HLS_MANIFEST": "★★ HLS 원본 후보",
        "DASH_MANIFEST": "DASH 매니페스트 (세그먼트 분석/다운로드 지원)",
        "HLS_SEGMENT": "HLS 세그먼트",
        "OTHER_VIDEO": "★ 기타 영상",
        "PLAYER_ASSET": "플레이어 자산",
        "OTHER_MEDIA": "기타 미디어",
    }.get(kind, kind)


def candidate_priority(candidate):
    kind = candidate_kind(candidate)
    status = safe_text(candidate.get("status"))
    confidence = safe_text(candidate.get("player_confidence")).upper()
    linked = confidence in {"CONFIRMED", "PROBABLE"}
    # A player-linked stream is more useful than an unrelated large media file.
    if kind == "PLAYER_ASSET":
        priority = 99
    elif linked and kind == "DIRECT_MP4":
        priority = 0
    elif linked and kind == "HLS_MANIFEST":
        priority = 1
    elif linked and kind == "DASH_MANIFEST":
        priority = 2
    elif linked and kind == "OTHER_VIDEO":
        priority = 2
    elif kind == "DIRECT_MP4" and status == "STRONG_DIRECT_CANDIDATE":
        priority = 3
    elif kind == "DIRECT_MP4":
        priority = 4
    elif kind == "HLS_MANIFEST":
        priority = 5
    elif kind == "DASH_MANIFEST":
        priority = 6
    elif kind == "OTHER_VIDEO":
        priority = 7
    elif kind == "HLS_SEGMENT":
        priority = 8
    else:
        priority = 8

    size = safe_int(candidate.get("size"), 0) or 0
    score = candidate.get("score")
    try:
        score_value = float(score)
    except (TypeError, ValueError):
        score_value = 0.0
    return (priority, -score_value, -size, candidate.get("id", ""))


def all_session_dirs():
    """Return every analysis session that contains a readable media analysis."""
    if not RESULTS_ROOT.exists():
        raise FileNotFoundError(f"결과 폴더가 없습니다: {RESULTS_ROOT}")
    sessions = [p for p in RESULTS_ROOT.glob("analysis_*") if p.is_dir()]
    sessions.sort(key=lambda p: (p.stat().st_mtime, p.name))
    return sessions


def latest_session_dir():
    sessions = all_session_dirs()
    if not sessions:
        raise FileNotFoundError(f"분석 세션 폴더가 없습니다: {RESULTS_ROOT}")
    return sessions[-1]


def load_analysis(session_dir):
    analysis_dir = session_dir / "analysis"
    candidates = [
        analysis_dir / "media_analysis.json",
        session_dir / "media_analysis.json",
    ]

    analysis_file = next((p for p in candidates if p.exists()), None)

    if analysis_file is None:
        raise FileNotFoundError(
            "media_analysis.json을 찾지 못했습니다.\n"
            f"검색 위치: {analysis_dir}"
        )

    with analysis_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return analysis_file, data


def looks_like_candidate(obj):
    if not isinstance(obj, dict):
        return False

    url = (
        obj.get("url")
        or obj.get("media_url")
        or obj.get("request_url")
        or obj.get("source_url")
    )

    category = safe_text(obj.get("category"))
    status_value = obj.get("downloadability")
    if isinstance(status_value, dict):
        status_value = status_value.get("status") or status_value.get("verdict")
    status = safe_text(status_value or obj.get("download_status") or obj.get("status"))

    mime = normalize_mime(
        obj.get("mime") or obj.get("mime_type") or obj.get("content_type")
    )
    return (
        is_http_url(url)
        and (
            category in MEDIA_CATEGORIES
            or status in DIRECT_STATUSES
            or mime.startswith(("video/", "audio/"))
            or mime in HLS_MIMES
            or "dash+xml" in mime
            or ".m3u8" in safe_text(url).lower()
            or ".mpd" in safe_text(url).lower()
            or ".mp4" in safe_text(url).lower()
            or ".ts" in safe_text(url).lower()
            # Extensionless CDN media URLs are common. Accept only when the
            # browser explicitly classified the request as a media resource
            # and there is corroborating response evidence.
            or (
                safe_text(obj.get("resource_type") or obj.get("resourceType")).lower() in {"media", "video", "audio"}
                and (
                    safe_int(obj.get("status_code") or obj.get("http") or obj.get("status")) in range(200, 400)
                    or bool(obj.get("content_length") or obj.get("size"))
                    or mime.startswith(("video/", "audio/"))
                )
            )
        )
    )


def normalize_candidate(obj):
    url = (
        obj.get("url")
        or obj.get("media_url")
        or obj.get("request_url")
        or obj.get("source_url")
    )

    mime = (
        obj.get("mime")
        or obj.get("mime_type")
        or obj.get("content_type")
        or ""
    )

    player = (
        obj.get("player")
        or obj.get("player_id")
        or obj.get("player_relation")
        or ""
    )

    relation_obj = obj.get("player_relation")
    relation_confidence = relation_obj.get("confidence", "") if isinstance(relation_obj, dict) else ""
    player_confidence = obj.get("player_confidence") or obj.get("player_status") or relation_confidence

    status_value = obj.get("downloadability")
    if isinstance(status_value, dict):
        status_value = status_value.get("status") or status_value.get("verdict")
    status = (
        status_value
        or obj.get("download_status")
        or obj.get("status")
        or ""
    )

    return {
        "id": safe_text(
            obj.get("candidate")
            or obj.get("candidate_id")
            or obj.get("id")
        ),
        "category": safe_text(obj.get("category") or (
            "MEDIA_DATA" if safe_text(obj.get("resource_type") or obj.get("resourceType")).lower() in {"media", "video", "audio"} else ""
        )),
        "status": safe_text(status),
        "score": obj.get("score"),
        "http": obj.get("http") if obj.get("http") is not None else obj.get("status_code"),
        "mime": normalize_mime(mime),
        "size": obj.get("size") if obj.get("size") is not None else obj.get("content_length"),
        "range": safe_text(
            obj.get("range")
            or obj.get("content_range")
            or obj.get("accept_ranges")
        ),
        "player": safe_text(player),
        "player_confidence": safe_text(player_confidence),
        "request_context": obj.get("request_context") if isinstance(obj.get("request_context"), dict) else {},
        "request_id": obj.get("request_id") or obj.get("requestId"),
        "resource_type": safe_text(obj.get("resource_type") or obj.get("resourceType")),
        "status_code": obj.get("status_code") or obj.get("http"),
        "content_length": obj.get("content_length") or obj.get("size"),
        "frame_url": safe_text(obj.get("frame_url") or obj.get("source_frame_url")),
        "separate_tab_id": safe_text(obj.get("separate_tab_id") or obj.get("candidate_id")),
        "url": safe_text(url),
        "source_site": safe_text(
            obj.get("page_site_at_event")
            or obj.get("site")
            or obj.get("site_name")
            or obj.get("source_site")
            or obj.get("page_host")
        ),
        "video_title": safe_text(
            obj.get("video_title") or obj.get("media_title") or obj.get("player_title")
            or obj.get("content_title")
        ),
        "page_title": safe_text(
            obj.get("page_title_at_event") or obj.get("page_title") or obj.get("title")
            or (obj.get("page", {}).get("title") if isinstance(obj.get("page"), dict) else None)
        ),
        "page_url": safe_text(
            obj.get("page_url_at_event") or obj.get("page_url")
            or (obj.get("page", {}).get("url") if isinstance(obj.get("page"), dict) else None)
        ),
        # Preserve episode identity captured by episode_scan.py. Previously these
        # fields were discarded while normalizing candidates, so the episode
        # label could disappear before output_folder_for()/candidate_title().
        "episode_id": safe_text(obj.get("episode_id")),
        "episode_title": safe_text(obj.get("episode_title")),
        "episode_number": obj.get("episode_number"),
        "season": obj.get("season"),
        "episode_url": safe_text(obj.get("episode_url")),
        "episode_mapping_status": safe_text(obj.get("episode_mapping_status")),
        "episode_mapping_evidence": obj.get("episode_mapping_evidence") or [],
        "player_id": safe_text(relation_obj.get("player_id") if isinstance(relation_obj, dict) else obj.get("player_id")),
        "duration_seconds": safe_int(
            obj.get("player_duration_seconds")
            or obj.get("duration_seconds")
            or ((obj.get("playback") or {}).get("duration") if isinstance(obj.get("playback"), dict) else None)
        ),
    }


def _canonical_media_url(url):
    """Keep query credentials intact, but ignore URL fragments for identity."""
    try:
        parts = urlsplit(str(url or ""))
        return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path, parts.query, ""))
    except Exception:
        return str(url or "")


def _candidate_metadata_score(candidate):
    score = 0
    score += 8 if candidate.get("page_url") else 0
    score += 8 if candidate.get("page_title") else 0
    score += 5 if candidate.get("source_site") else 0
    score += 4 if candidate.get("player_id") else 0
    score += 3 if str(candidate.get("player_confidence", "")).upper() == "CONFIRMED" else 0
    score += 2 if candidate.get("duration_seconds") else 0
    score += 1 if candidate.get("http") is not None else 0
    return score


def collect_candidates(data):
    # A media URL is one downloadable asset even if the same URL was discovered
    # once from the source page and again from its CDN/player trace.
    by_url = {}

    def merge_candidate(existing, incoming):
        if _candidate_metadata_score(incoming) > _candidate_metadata_score(existing):
            preferred, secondary = incoming, existing
        else:
            preferred, secondary = existing, incoming
        merged = dict(secondary)
        for key, value in preferred.items():
            if value not in (None, "", [], {}):
                merged[key] = value
        # Keep all page provenance, but only one downloadable media asset.
        source_pages = set(existing.get("source_page_urls", [])) | set(incoming.get("source_page_urls", []))
        source_pages.update(x for x in (existing.get("page_url"), incoming.get("page_url")) if x)
        if source_pages:
            merged["source_page_urls"] = sorted(source_pages)
        if not merged.get("request_context"):
            merged["request_context"] = existing.get("request_context") or incoming.get("request_context") or {}
        for field in ("request_id", "frame_url", "separate_tab_id"):
            if not merged.get(field):
                merged[field] = existing.get(field) or incoming.get(field)
        source_page = preferred.get("page_url") or secondary.get("page_url")
        if source_page:
            try:
                merged["source_site"] = (urlsplit(source_page).hostname or "").lower()
            except Exception:
                pass
        return merged

    def walk(obj):
        if isinstance(obj, dict):
            if looks_like_candidate(obj):
                candidate = normalize_candidate(obj)
                key = _canonical_media_url(candidate["url"])
                if key:
                    if key in by_url:
                        by_url[key] = merge_candidate(by_url[key], candidate)
                    else:
                        by_url[key] = candidate
            for value in obj.values():
                walk(value)
        elif isinstance(obj, list):
            for value in obj:
                walk(value)

    walk(data)
    found = list(by_url.values())
    found.sort(key=candidate_priority)
    return found


def _merge_candidate_metadata(existing, incoming):
    if _candidate_metadata_score(incoming) > _candidate_metadata_score(existing):
        preferred, secondary = incoming, existing
    else:
        preferred, secondary = existing, incoming
    merged = dict(secondary)
    for key, value in preferred.items():
        if value not in (None, "", [], {}):
            merged[key] = value
    source_pages = set(existing.get("source_page_urls", [])) | set(incoming.get("source_page_urls", []))
    source_pages.update(x for x in (existing.get("page_url"), incoming.get("page_url")) if x)
    if source_pages:
        merged["source_page_urls"] = sorted(source_pages)
    source_page = merged.get("page_url")
    if source_page:
        try:
            merged["source_site"] = (urlsplit(source_page).hostname or "").lower()
        except Exception:
            pass
    if not merged.get("request_context"):
        merged["request_context"] = existing.get("request_context") or incoming.get("request_context") or {}
    for field in ("request_id", "frame_url", "separate_tab_id"):
        if not merged.get(field):
            merged[field] = existing.get(field) or incoming.get(field)
    return merged


def display_value(value, fallback="None"):
    if value is None or value == "":
        return fallback
    return str(value)


def safe_filename(value, fallback="video"):
    value = safe_text(value, fallback)
    value = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", value)
    value = re.sub(r"\s+", " ", value).strip(" ._")
    return (value or fallback)[:100]


def candidate_site_label(candidate):
    page_url = candidate.get("page_url")
    if page_url:
        try:
            host = (urlparse(page_url).hostname or "").lower()
            if host:
                return host
        except Exception:
            pass
    source_site = safe_text(candidate.get("source_site")).lower()
    media_host = host_from_url(candidate.get("url", "")).lower()
    if source_site and source_site != media_host:
        return source_site
    # A media host is not necessarily the website the user visited. Do not
    # mislabel a CDN as a separate source site when page provenance is absent.
    return "unknown-source-site"


def candidate_title(candidate, index=None):
    title = safe_text(candidate.get("episode_title") or candidate.get("page_title") or candidate.get("video_title"))
    episode = candidate.get("episode_number")
    season = candidate.get("season")
    if episode not in (None, ""):
        try:
            ep_num = int(str(episode).strip())
            season_num = int(str(season).strip()) if season not in (None, "") else None
            prefix = f"S{season_num:02d}E{ep_num:02d}" if season_num is not None else f"E{ep_num:02d}"
        except (TypeError, ValueError):
            prefix = f"{episode}화"
        if not title.startswith(prefix):
            title = f"{prefix} - {title}" if title else prefix
    if title:
        return title
    # Avoid presenting opaque CDN file names as if they were verified titles.
    return f"영상 후보 {index or candidate.get('id') or 'unknown'}"


def _redacted_evidence_url(value):
    """Keep a useful URL reference in reports without signed query values."""
    try:
        parts = urlsplit(str(value or ""))
        if not parts.scheme or not parts.netloc:
            return str(value or "")
        return urlunsplit((parts.scheme, parts.netloc, parts.path, "[query-redacted]" if parts.query else "", ""))
    except Exception:
        return ""


def write_candidate_details_report(candidates):
    """Store technical candidate metadata separately from the CMD picker."""
    report_root = DOWNLOADS_ROOT / "_reports"
    report_root.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%y%m%d_%H%M%S")
    json_path = report_root / f"download_candidate_details_{stamp}.json"
    text_path = report_root / f"download_candidate_details_{stamp}.txt"
    rows = []
    for index, candidate in enumerate(candidates, 1):
        rows.append({
            "display_number": index,
            "site": candidate_site_label(candidate),
            "title": candidate_title(candidate, index),
            "title_source": "page_title" if safe_text(candidate.get("page_title")) else ("video_metadata" if safe_text(candidate.get("video_title")) else "unknown"),
            "media_server": host_from_url(candidate.get("url", "")),
            "media_url_reference": _redacted_evidence_url(candidate.get("url", "")),
            "candidate_id": candidate.get("id"),
            "candidate_kind": candidate_kind(candidate),
            "category": candidate.get("category"),
            "http_status": candidate.get("http"),
            "mime": candidate.get("mime"),
            "duration_seconds": candidate.get("duration_seconds"),
            "player_id": candidate.get("player_id") or candidate.get("player"),
            "player_confidence": candidate.get("player_confidence"),
            "source_page_reference": _redacted_evidence_url(candidate.get("page_url", "")),
            "analysis_session": candidate.get("analysis_session"),
            "source_sessions": candidate.get("session_refs", []),
            "source_page_urls": [_redacted_evidence_url(x) for x in candidate.get("source_page_urls", [])],
        })
    payload = {
        "schema": "VideoInspector V3 download candidate details v38",
        "created_local": time.strftime("%Y-%m-%d %H:%M:%S"),
        "candidate_count": len(rows),
        "note": "Technical details are stored separately from the interactive CMD list. URL query values are redacted.",
        "items": rows,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["VideoInspector V3 - Download Candidate Details V38", f"후보 수: {len(rows)}", "URL query values are redacted.", ""]
    for row in rows:
        lines.extend([
            f"[{row['display_number']}] {row['site']} | {row['title']}",
            f"  media_server={row['media_server']}",
            f"  kind={row['candidate_kind']} category={row['category']}",
            f"  http={row['http_status']} mime={row['mime']} duration={row['duration_seconds']}",
            f"  candidate_id={row['candidate_id']} player={row['player_id']} confidence={row['player_confidence']}",
            f"  page={row['source_page_reference']}",
            f"  media={row['media_url_reference']}",
            f"  sessions={', '.join(row['source_sessions'])}", ""
        ])
    text_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, text_path



def _walk_strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from _walk_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _walk_strings(v, f"{path}[{i}]")
    elif isinstance(obj, (str, int, float, bool)):
        yield path.lower(), str(obj)


def _event_context(obj):
    """Extract only non-secret correlation metadata from one JSONL event."""
    def pick(*names):
        for name in names:
            value = obj.get(name) if isinstance(obj, dict) else None
            if isinstance(value, (str, int)) and str(value).strip():
                return str(value).strip()
        return ""
    page = pick("page_url_at_event", "page_url", "source_page_url")
    page_obj = obj.get("page") if isinstance(obj, dict) else None
    if not page and isinstance(page_obj, dict):
        page = safe_text(page_obj.get("url"))
    player = pick("player_id", "player")
    relation = obj.get("player_relation") if isinstance(obj, dict) else None
    if not player and isinstance(relation, dict):
        player = safe_text(relation.get("player_id"))
    candidate_id = pick("candidate_id", "candidate")
    frame = pick("frame_id", "frameId")
    return {"page_url": page, "player_id": player, "candidate_id": candidate_id, "frame_id": frame}


def _same_page_context(event_page, candidate_page):
    if not event_page or not candidate_page:
        return False
    try:
        a, b = urlsplit(event_page), urlsplit(candidate_page)
        return (a.scheme.lower(), a.netloc.lower(), a.path.rstrip("/")) == (b.scheme.lower(), b.netloc.lower(), b.path.rstrip("/"))
    except Exception:
        return event_page == candidate_page


def _observed_key_events(session_dir, candidate):
    """Read-only scan of request metadata; payloads, keys and license bodies are never read."""
    evidence = []
    candidate_host = host_from_url(candidate.get("url", ""))
    needles = ("key", "license", "licence", "widevine", "playready", "fairplay", "drm")
    for path in session_dir.rglob("*.jsonl"):
        try:
            with path.open("r", encoding="utf-8", errors="replace") as stream:
                for line_no, line in enumerate(stream, 1):
                    if not any(n in line.lower() for n in needles):
                        continue
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    flat = list(_walk_strings(obj))
                    url = next((v for k, v in flat if k.endswith(("url", "request_url", "response_url")) and v.startswith(("http://", "https://"))), "")
                    path_text = urlparse(url).path.lower() if url else ""
                    labels = " ".join(v.lower() for k, v in flat if any(t in k for t in ("type", "kind", "event", "resource")))
                    joined = (path_text + " " + labels).lower()
                    is_license = any(x in joined for x in ("license", "licence", "widevine", "playready", "fairplay"))
                    is_key = ("key" in path_text or "key" in labels) and not is_license
                    if not (is_license or is_key):
                        continue
                    host = host_from_url(url) if url else None
                    if not is_license and host and candidate_host and host != candidate_host:
                        continue
                    status = next((v for k, v in flat if (k.endswith("status") or "status_code" in k) and v.isdigit()), None)
                    method = next((v.upper() for k, v in flat if "method" in k and v.upper() in ("GET", "POST")), None)
                    ctx = _event_context(obj)
                    candidate_id = safe_text(candidate.get("id"))
                    player_id = safe_text(candidate.get("player_id") or candidate.get("player"))
                    page_url = safe_text(candidate.get("page_url"))
                    matches = []
                    if candidate_id and ctx["candidate_id"] and candidate_id == ctx["candidate_id"]:
                        matches.append("CANDIDATE_ID")
                    if player_id and ctx["player_id"] and player_id == ctx["player_id"]:
                        matches.append("PLAYER_ID")
                    if _same_page_context(ctx["page_url"], page_url):
                        matches.append("PAGE_URL")
                    evidence.append({
                        "file": str(path.relative_to(session_dir)), "line": line_no,
                        "event_url_host": host, "http_status": int(status) if status else None,
                        "method": method, "event_class": "LICENSE_SIGNAL" if is_license else "KEY_SIGNAL",
                        "correlation_matches": matches,
                        "correlation_status": "CANDIDATE_CONTEXT_MATCH" if matches else "SESSION_ONLY",
                        "signal": "request metadata only; payload omitted"
                    })
        except OSError:
            continue
    return evidence


def _observed_media_responses(session_dir, target_urls):
    """Find browser-observed successful responses for exact manifest segment URLs."""
    targets = {u.split("#", 1)[0] for u in target_urls if u}
    if not targets:
        return []
    found = []
    for path in session_dir.rglob("*.jsonl"):
        try:
            with path.open("r", encoding="utf-8", errors="replace") as stream:
                for line_no, line in enumerate(stream, 1):
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    flat = list(_walk_strings(obj))
                    url = next((v for k, v in flat if k.endswith(("url", "request_url", "response_url")) and v.startswith(("http://", "https://"))), "")
                    if not url or url.split("#", 1)[0] not in targets:
                        continue
                    status_text = next((v for k, v in flat if (k.endswith("status") or "status_code" in k) and v.isdigit()), None)
                    size_text = next((v for k, v in flat if any(t in k for t in ("content_length", "encoded_data_length", "body_size", "response_size", "transfer_size", "bytes_received")) and v.isdigit()), None)
                    status = int(status_text) if status_text else None
                    size = int(size_text) if size_text else None
                    found.append({"file": str(path.relative_to(session_dir)), "line": line_no,
                                  "http_status": status, "response_size_bytes": size,
                                  "response_success": bool(status is not None and 200 <= status < 300),
                                  "positive_size_observed": bool(size is not None and size > 0)})
        except OSError:
            continue
    return found


def _candidate_verdict_reason_codes(result):
    codes = []
    if result.get("protection_discovery_status") == "AES128_CONFIRMED":
        codes.append("HLS_AES128_DECLARATION_FOUND")
    elif result.get("protection_discovery_status") == "PROTECTION_SIGNAL_FOUND":
        codes.append("PROTECTION_SIGNAL_FOUND_NOT_FULLY_CLASSIFIED")
    elif str(result.get("protection_discovery_status", "")).startswith("NO_"):
        codes.append("NO_PROTECTION_TAG_IN_INSPECTED_MANIFEST_ONLY")
    else:
        codes.append("PROTECTION_STATUS_UNKNOWN")
    if result.get("drm_classification", "").startswith("DRM_EVIDENCE_CORRELATED"):
        codes.append("LICENSE_LIKE_EVENT_CORRELATED_BY_CONTEXT_NOT_VALIDATED")
    elif result.get("drm_signal_observed"):
        codes.append("LICENSE_LIKE_EVENT_SESSION_ONLY")
    else:
        codes.append("NO_LICENSE_LIKE_EVENT_OBSERVED_IN_AVAILABLE_LOGS")
    if result.get("actual_media_data_observed"):
        codes.append("MEDIA_RESPONSE_METADATA_OBSERVED_NOT_FULL_FILE_VERIFIED")
    else:
        codes.append("MEDIA_DATA_NOT_CONFIRMED")
    if result.get("official_download_path", "NOT_CHECKED") == "NOT_CHECKED":
        codes.append("OFFICIAL_DOWNLOAD_PATH_NOT_VERIFIED")
    codes.append("DOWNLOAD_AUTHORIZATION_NOT_ASSESSED")
    return codes


def diagnose_candidate_protection(candidate):
    """Two-stage, per-candidate protection discovery and media-access assessment."""
    from hls_downloader import fetch_text, parse_media_playlist
    kind = candidate_kind(candidate)
    result = {
        "schema": "VideoInspector V3 protection preflight v38",
        "site": candidate_site_label(candidate), "page_title": candidate_title(candidate),
        "media_host": host_from_url(candidate.get("url", "")), "candidate_kind": kind,
        "protection_discovery_status": "UNKNOWN", "encryption": "UNKNOWN", "method": [],
        "key_uri_declared": False, "key_formats": [], "drm_systems_declared": [], "key_request_observed": False,
        "key_response_observed": False, "key_http_statuses": [],
        "license_request_observed": False, "license_response_observed": False,
        "drm_signal_observed": False, "drm_required": "UNKNOWN",
        "license_signal_scope": "NOT_OBSERVED",
        "license_candidate_correlation": "NOT_ESTABLISHED",
        "drm_classification": "UNKNOWN_NOT_CONFIRMED",
        "official_download_path": "NOT_CHECKED",
        "manifest_access_status": "NOT_APPLICABLE",
        "media_access_status": "UNCONFIRMED",
        "actual_media_data_observed": False,
        "processing_verification_status": "NOT_TESTED",
        "download_assessment": "UNKNOWN", "evidence": [], "limitations": []
    }
    session_name = safe_text(candidate.get("analysis_session"))
    session_dir = RESULTS_ROOT / session_name if session_name else None
    observed_media = []
    if session_dir and session_dir.exists():
        events = _observed_key_events(session_dir, candidate)
        result["evidence"].extend(events)
        key_events = [x for x in events if x["event_class"] == "KEY_SIGNAL"]
        license_events = [x for x in events if x["event_class"] == "LICENSE_SIGNAL"]
        result["key_request_observed"] = any(x.get("method") for x in key_events)
        result["key_response_observed"] = any(x.get("http_status") is not None for x in key_events)
        result["key_http_statuses"] = sorted(set(x["http_status"] for x in key_events if x.get("http_status") is not None))
        result["license_request_observed"] = any(x.get("method") for x in license_events)
        result["license_response_observed"] = any(x.get("http_status") is not None for x in license_events)
        result["drm_signal_observed"] = bool(license_events)
        if license_events:
            correlated = [x for x in license_events if x.get("correlation_matches")]
            result["license_signal_scope"] = "CANDIDATE_CONTEXT_OBSERVED" if correlated else "SESSION_LEVEL_OBSERVED"
            result["license_candidate_correlation"] = (
                "CORRELATED_BY_" + "+".join(sorted({m for x in correlated for m in x.get("correlation_matches", [])}))
                if correlated else "NOT_ESTABLISHED"
            )
    else:
        result["limitations"].append("원본 세션 JSONL을 찾지 못해 키/라이선스 요청 이력을 확인하지 못함")

    # Stage 1: discover protection from manifest declarations; no key/license payloads are fetched.
    if kind == "HLS_MANIFEST":
        try:
            text = fetch_text(candidate["url"], timeout=20)
            result["manifest_access_status"] = "MANIFEST_RESPONSE_RECEIVED"
            parsed = parse_media_playlist(text, candidate["url"])
            playlists = [parsed]
            if parsed.get("variants"):
                playlists = []
                for variant in [v for v in parsed["variants"] if v.get("uri")][:8]:
                    try:
                        playlists.append(parse_media_playlist(fetch_text(variant["uri"], timeout=20), variant["uri"]))
                    except Exception as exc:
                        result["limitations"].append(f"하위 HLS 목록 확인 실패: {type(exc).__name__}: {exc}")
            declarations = [item for pl in playlists for item in pl.get("encrypted", [])]
            segment_urls = [seg.get("url") for pl in playlists for seg in pl.get("segments", []) if seg.get("url")]
            if session_dir and session_dir.exists():
                observed_media = _observed_media_responses(session_dir, segment_urls)
                result["media_response_evidence"] = observed_media
            result["method"] = sorted(set(x.get("method", "UNKNOWN") for x in declarations))
            result["key_uri_declared"] = any(x.get("key_uri_present") for x in declarations)
            result["key_formats"] = sorted(set(str(x.get("keyformat", "identity")) for x in declarations))
            known_hls_drm = {
                "com.apple.streamingkeydelivery": "FAIRPLAY",
                "urn:uuid:edef8ba9-79d6-4ace-a3c8-27dcd51d21ed": "WIDEVINE",
                "com.microsoft.playready": "PLAYREADY",
            }
            result["drm_systems_declared"] = sorted(set(known_hls_drm[k.lower()] for k in result["key_formats"] if k.lower() in known_hls_drm))
            non_identity = any(x.get("keyformat", "identity") not in ("identity", "") for x in declarations)
            aes128 = any(x.get("method", "").upper() == "AES-128" for x in declarations)
            other_encryption = any(x.get("method", "").upper() not in ("AES-128", "NONE") for x in declarations)
            if aes128 and not non_identity and not other_encryption:
                result["protection_discovery_status"] = "AES128_CONFIRMED"
                result["encryption"] = "AES128_CONFIRMED"
                result["drm_required"] = "NOT_INDICATED_BY_HLS_KEYFORMAT"
            elif declarations and (non_identity or other_encryption):
                result["protection_discovery_status"] = "PROTECTION_SIGNAL_FOUND"
                result["encryption"] = "HLS_ENCRYPTION_OR_DRM_SIGNAL"
                result["drm_required"] = "POSSIBLE_NOT_CONFIRMED"
            else:
                result["protection_discovery_status"] = "NO_HLS_KEY_TAG_DETECTED"
                result["encryption"] = "NO_HLS_KEY_TAG_DETECTED"
                result["drm_required"] = "NOT_INDICATED_BY_HLS_KEYFORMAT"
        except Exception as exc:
            result["manifest_access_status"] = "MANIFEST_UNREACHABLE"
            result["limitations"].append(f"매니페스트 사전 확인 실패: {type(exc).__name__}: {exc}")
    elif kind == "DASH_MANIFEST":
        try:
            import re
            dash_text = fetch_text(candidate["url"], timeout=20)
            result["manifest_access_status"] = "MANIFEST_RESPONSE_RECEIVED"
            protection_tags = re.findall(r"<(?:(?:[A-Za-z0-9_-]+):)?ContentProtection\b([^>]*)>", dash_text, re.I)
            if protection_tags:
                result["protection_discovery_status"] = "PROTECTION_SIGNAL_FOUND"
                result["encryption"] = "DASH_CONTENT_PROTECTION_SIGNAL"
                schemes = sorted(set(re.findall(r"schemeIdUri=[\"']([^\"']+)", " ".join(protection_tags), re.I)))
                result["method"] = schemes
                known_dash_drm = {
                    "urn:uuid:edef8ba9-79d6-4ace-a3c8-27dcd51d21ed": "WIDEVINE",
                    "urn:uuid:9a04f079-9840-4286-ab92-e65be0885f95": "PLAYREADY",
                    "urn:uuid:94ce86fb-07ff-4f43-adb8-93d2fa968ca2": "FAIRPLAY",
                }
                result["drm_systems_declared"] = sorted(set(known_dash_drm[x.lower()] for x in schemes if x.lower() in known_dash_drm))
                result["drm_required"] = "KNOWN_DRM_SYSTEM_DECLARED_IN_MANIFEST" if result["drm_systems_declared"] else "POSSIBLE_NOT_CONFIRMED"
            else:
                result["protection_discovery_status"] = "NO_DASH_CONTENTPROTECTION_TAG_DETECTED"
                result["encryption"] = "NO_DASH_CONTENTPROTECTION_TAG_DETECTED"
                result["drm_required"] = "NOT_INDICATED_BY_MANIFEST"
        except Exception as exc:
            result["manifest_access_status"] = "MANIFEST_UNREACHABLE"
            result["limitations"].append(f"DASH 매니페스트 확인 실패: {type(exc).__name__}: {exc}")
    else:
        result["limitations"].append("직접 미디어 URL만으로는 보호 방식을 확정할 수 없음")

    # Known DRM system identifiers in the manifest are explicit declaration evidence.
    if result.get("drm_systems_declared"):
        result["drm_classification"] = "DRM_DECLARATION_CONFIRMED"
        result["drm_required"] = "KNOWN_DRM_SYSTEM_DECLARED_IN_MANIFEST"
        result["limitations"].append("매니페스트에 알려진 DRM 시스템 식별자가 선언됨. 실제 라이선스 발급 성공이나 복호화 성공은 별도 검증되지 않음")

    # License traffic is an independent signal; it is never inferred from an AES-128 key request.
    if result["drm_signal_observed"] and not result.get("drm_systems_declared"):
        if result["license_candidate_correlation"].startswith("CORRELATED_BY_"):
            result["drm_required"] = "CANDIDATE_CORRELATED_LICENSE_LIKE_TRAFFIC"
            result["drm_classification"] = "DRM_EVIDENCE_CORRELATED_NOT_CRYPTOGRAPHICALLY_VERIFIED"
            result["limitations"].append("라이선스 형태의 요청이 후보의 페이지/플레이어/후보 식별자와 연결됐으나, 요청 내용과 실제 라이선스 유효성은 확인하지 않음")
        else:
            result["drm_required"] = "LICENSE_LIKE_TRAFFIC_OBSERVED_NOT_ATTRIBUTED_TO_CANDIDATE"
            result["drm_classification"] = "POSSIBLE_NOT_CONFIRMED"
            result["limitations"].append("라이선스 형태의 요청이 세션에서 관찰됐지만 후보와 연결할 식별자가 없어 해당 영상의 DRM으로 확정하지 않음")
    elif result["protection_discovery_status"] == "PROTECTION_SIGNAL_FOUND" and not result.get("drm_systems_declared"):
        result["drm_classification"] = "POSSIBLE_NOT_CONFIRMED"
    elif result["protection_discovery_status"] == "AES128_CONFIRMED":
        result["drm_classification"] = "NOT_INDICATED_BY_HLS_AES128_DECLARATION"
    elif result["protection_discovery_status"].startswith("NO_"):
        result["drm_classification"] = "NO_DRM_SIGNAL_IN_INSPECTED_MANIFEST"

    # Stage 2: media-data evidence. A manifest response is not a media-file response.
    try:
        status = int(candidate.get("http")) if candidate.get("http") is not None else None
    except (TypeError, ValueError):
        status = None
    try:
        size = int(candidate.get("size")) if candidate.get("size") is not None else None
    except (TypeError, ValueError):
        size = None
    if kind in {"DIRECT_MP4", "OTHER_VIDEO"} and status is not None and 200 <= status < 300 and size is not None and size > 0:
        result["media_access_status"] = "MEDIA_RESPONSE_METADATA_CONFIRMED"
        result["actual_media_data_observed"] = True
    elif kind in {"DIRECT_MP4", "OTHER_VIDEO"} and status in (401, 403, 404, 429):
        result["media_access_status"] = "ACCESS_BLOCKED_OR_NOT_FOUND"
    elif kind == "HLS_MANIFEST" and any(x.get("response_success") and x.get("positive_size_observed") for x in observed_media):
        result["media_access_status"] = "SEGMENT_RESPONSE_METADATA_CONFIRMED"
        result["actual_media_data_observed"] = True
    elif kind in {"HLS_MANIFEST", "DASH_MANIFEST"}:
        result["media_access_status"] = "MANIFEST_ONLY_MEDIA_SEGMENTS_UNVERIFIED"
        result["limitations"].append("매니페스트 응답만으로 실제 영상 세그먼트 수신을 확정하지 않음. 세그먼트 URL과 원본 JSONL 이벤트가 정확히 일치하고 성공 상태·양수 응답 크기가 기록된 경우에만 수신 메타데이터를 확인함")
    else:
        result["media_access_status"] = "MEDIA_RESPONSE_UNCONFIRMED"
    result["download_assessment"] = (
        "PROTECTION_FOUND_MEDIA_UNCONFIRMED" if result["protection_discovery_status"] in ("AES128_CONFIRMED", "PROTECTION_SIGNAL_FOUND") and not result["actual_media_data_observed"]
        else "MEDIA_RESPONSE_OBSERVED_PROTECTION_UNKNOWN" if result["actual_media_data_observed"] and result["protection_discovery_status"] == "UNKNOWN"
        else "PROTECTION_AND_MEDIA_EVIDENCE_PARTIAL" if result["protection_discovery_status"] != "UNKNOWN" or result["actual_media_data_observed"]
        else "UNKNOWN_NEEDS_MORE_EVIDENCE"
    )
    result["processing_verification_status"] = "NOT_TESTED"
    # This preflight does not inspect service terms or official download controls.
    # Media response evidence alone cannot establish copying/download authorization.
    explicit_official_url = safe_text(candidate.get("official_download_url"))
    explicit_official_flag = str(candidate.get("download_path_type", "")).strip().lower() in {"official", "authorized", "service_provided"}
    if explicit_official_url and explicit_official_flag:
        result["official_download_path"] = "DECLARED_BY_SOURCE_METADATA_NOT_LIVE_VERIFIED"
    else:
        result["official_download_path"] = "NOT_CHECKED"
    result["authorization_status"] = "NOT_ASSESSED_FROM_NETWORK_EVIDENCE"
    result["evidence_quality"] = {
        "candidate_identity": "PAGE_AND_PLAYER_CONTEXT_AVAILABLE" if candidate.get("page_url") or candidate.get("player_id") else "INSUFFICIENT_CONTEXT",
        "manifest": result["manifest_access_status"],
        "media_response": result["media_access_status"],
        "license_correlation": result["license_candidate_correlation"],
        "authorization_source": "EXPLICIT_SOURCE_METADATA" if result["official_download_path"].startswith("DECLARED") else "NO_AUTHORIZATION_SOURCE"
    }
    result["final_verdict"] = {
        "protection": result["protection_discovery_status"],
        "drm": result["drm_classification"],
        "media_access": result["media_access_status"],
        "downloadability": "NOT_ESTABLISHED_BY_PREFLIGHT",
        "authorization": result["authorization_status"],
        "official_download_path": result["official_download_path"],
        "reason_codes": _candidate_verdict_reason_codes(result),
        "reason": "네트워크 관찰은 기술적 보호·접근 증거만 제공하며, 서비스 정책/권리자의 다운로드 허용 여부를 단독으로 증명하지 않음"
    }
    return result


def write_protection_preflight_report(candidates):
    root = DOWNLOADS_ROOT / "_reports"
    root.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    rows = []
    for index, candidate in enumerate(candidates, 1):
        try:
            rows.append(diagnose_candidate_protection(candidate))
        except Exception as exc:
            # One malformed candidate must not abort the complete preflight batch.
            rows.append({
                "schema": "VideoInspector V3 protection preflight v38",
                "site": safe_text((candidate or {}).get("source_site")) if isinstance(candidate, dict) else "UNKNOWN",
                "page_title": safe_text((candidate or {}).get("page_title")) if isinstance(candidate, dict) else f"candidate-{index}",
                "media_host": None, "candidate_kind": "UNKNOWN",
                "protection_discovery_status": "UNKNOWN", "encryption": "UNKNOWN", "method": [],
                "key_uri_declared": False, "key_formats": [], "drm_systems_declared": [], "key_request_observed": False, "key_response_observed": False,
                "key_http_statuses": [], "license_request_observed": False, "license_response_observed": False,
                "drm_signal_observed": False, "drm_required": "UNKNOWN", "license_signal_scope": "UNKNOWN",
                "license_candidate_correlation": "NOT_ESTABLISHED", "drm_classification": "UNKNOWN_NOT_CONFIRMED",
                "official_download_path": "NOT_CHECKED", "manifest_access_status": "NOT_CHECKED",
                "media_access_status": "UNCONFIRMED", "actual_media_data_observed": False,
                "processing_verification_status": "NOT_TESTED", "download_assessment": "UNKNOWN_NEEDS_MORE_EVIDENCE",
                "evidence": [], "limitations": [f"후보 {index} 진단 중 예외: {type(exc).__name__}: {exc}"],
                "final_verdict": {"protection": "UNKNOWN", "drm": "UNKNOWN_NOT_CONFIRMED",
                                  "media_access": "UNCONFIRMED", "downloadability": "NOT_ESTABLISHED_BY_PREFLIGHT",
                                  "authorization": "NOT_ASSESSED", "reason": "후보별 진단 예외로 판정 불가"}
            })
    payload = {
        "schema": "VideoInspector V3 protection preflight batch v38",
        "created_local": time.strftime("%Y-%m-%d %H:%M:%S"),
        "candidate_count": len(rows), "items": rows,
        "interpretation": {
            "stage_1": "protection discovery from manifest declarations and observed request metadata",
            "stage_2": "media response evidence; manifest response alone is not proof of media segment access",
            "processing_verification": "not performed by preflight",
            "key_license_payloads": "never read or stored"
        },
        "policy": "No key retrieval, no license exchange, no decryption, no DRM/access-control bypass."
    }
    jp = root / f"protection_preflight_{stamp}.json"
    tp = root / f"protection_preflight_{stamp}.txt"
    jp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["VideoInspector V3 - Protection Preflight V38", f"검사 후보: {len(rows)}", ""]
    for i, row in enumerate(rows, 1):
        lines += [f"[{i}] {row['site']} | {row['page_title']}",
                  f"  보호 방식 발견: {row['protection_discovery_status']} | 암호화: {row['encryption']} | 방식: {', '.join(row['method']) or '미확인'}",
                  f"  선언된 DRM 시스템: {', '.join(row.get('drm_systems_declared', [])) or '확인 안 됨'} | DRM 판정: {row['drm_classification']}",
                  f"  키 URI 선언: {row['key_uri_declared']} | 키 요청/응답: {row['key_request_observed']}/{row['key_response_observed']}",
                  f"  라이선스 요청/응답: {row['license_request_observed']}/{row['license_response_observed']} | 후보 연결: {row['license_candidate_correlation']} | DRM 판단: {row['drm_classification']}",
                  f"  매니페스트 접근: {row['manifest_access_status']} | 실제 미디어 데이터: {row['media_access_status']}",
                  f"  처리 검증: {row['processing_verification_status']} | 종합: {row['download_assessment']}",
                  f"  최종 다운로드 판정: {row['final_verdict']['downloadability']} | 공식 경로: {row['official_download_path']} | 권한: {row['final_verdict']['authorization']}",
                  f"  근거 코드: {'; '.join(row['final_verdict'].get('reason_codes', [])) or '미생성'}",
                  f"  추가 확인: {'; '.join(row['limitations']) or '없음'}", ""]
    tp.write_text("\n".join(lines), encoding="utf-8")
    return jp, tp, rows

def print_candidate(index, candidate):
    # Keep the interactive selection list to the three requested fields.
    print(f"[{index}] 사이트      : {candidate_site_label(candidate)}")
    print(f"    영상 제목   : {candidate_title(candidate, index)}")
    if candidate.get("episode_id") or candidate.get("episode_mapping_status"):
        print(f"    회차 연결   : {candidate.get('episode_mapping_status', 'MAPPED')} | 시즌 {candidate.get('season') or '-'} | 회차 {candidate.get('episode_number') or '-'}")
    print(f"    미디어 서버 : {host_from_url(candidate.get('url', '')) or '미확인'}")


def print_candidate_summary(candidates):
    print()
    print("=" * 78)
    print("VideoInspector V3 V43 - 사이트/영상별 다운로드 목록")
    print("=" * 78)
    print(f"다운로드 후보 : {len(candidates)}개")
    print("-" * 78)
    for i, candidate in enumerate(candidates[:MAX_DISPLAY_CANDIDATES], 1):
        print_candidate(i, candidate)
        print()
    if len(candidates) > MAX_DISPLAY_CANDIDATES:
        print(f"... 나머지 {len(candidates) - MAX_DISPLAY_CANDIDATES}개는 표시 생략")


def choose_action(candidates, include_excluded=False):
    eligible = [c for c in candidates if candidate_kind(c) in {"DIRECT_MP4", "HLS_MANIFEST", "DASH_MANIFEST", "OTHER_VIDEO"}]
    eligible_ids = {id(c) for c in eligible}
    print("다운로드 방식을 선택하세요.")
    print("  [1] 후보 하나 선택 다운로드")
    print(f"  [2] 전체 다운로드 가능 후보 순차 다운로드 ({len(eligible)}개)")
    print("  [3] 제외할 번호를 여러 개 입력하고 나머지 다운로드")
    episode_groups = {}
    for c in eligible:
        if c.get("episode_id") or c.get("episode_mapping_status") == "DIRECT_PAGE_SCAN":
            key = c.get("episode_id") or c.get("episode_url") or c.get("page_url")
            episode_groups.setdefault(str(key), []).append(c)
    print(f"  [4] 회차별 다운로드 목록 ({len(episode_groups)}개 회차 연결)")
    print("  [5] 선택 번호만 다운로드")
    print("  [Q] 종료")
    while True:
        try:
            value = input("선택: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return (None, eligible, []) if include_excluded else (None, eligible)
        if value in {"q", ""}:
            return (None, eligible, []) if include_excluded else (None, eligible)
        if value == "1":
            try:
                number = input(f"다운로드할 번호 (1-{min(len(candidates), MAX_DISPLAY_CANDIDATES)}, q=취소): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print()
                return (None, eligible, []) if include_excluded else (None, eligible)
            if number == "q":
                return (None, eligible, []) if include_excluded else (None, eligible)
            try:
                index = int(number)
                if 1 <= index <= min(len(candidates), MAX_DISPLAY_CANDIDATES):
                    selected = [candidates[index - 1]]
                    return (selected, eligible, []) if include_excluded else (selected, eligible)
            except ValueError:
                pass
            print("목록에 표시된 번호를 입력하세요.")
            continue
        if value == "2":
            return (eligible, eligible, []) if include_excluded else (eligible, eligible)
        if value == "5":
            try:
                raw = input("다운로드할 번호 (예: 1,3,5-8 / q=취소): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print()
                return (None, eligible, []) if include_excluded else (None, eligible)
            if raw == "q":
                return (None, eligible, []) if include_excluded else (None, eligible)
            try:
                numbers = set()
                for token in raw.split(","):
                    token = token.strip()
                    if not token:
                        continue
                    if "-" in token:
                        left, right = [int(part.strip()) for part in token.split("-", 1)]
                        if left > right:
                            raise ValueError
                        numbers.update(range(left, right + 1))
                    else:
                        numbers.add(int(token))
                max_number = min(len(candidates), MAX_DISPLAY_CANDIDATES)
                if not numbers or min(numbers) < 1 or max(numbers) > max_number:
                    raise ValueError
                ineligible = [n for n in sorted(numbers) if id(candidates[n - 1]) not in eligible_ids]
                if ineligible:
                    print("다운로드 불가 후보 번호가 포함되어 있습니다: " + ", ".join(map(str, ineligible)))
                    continue
            except ValueError:
                print("번호 형식이 올바르지 않습니다. 예: 1,3,5-8")
                continue
            selected = [candidates[n - 1] for n in sorted(numbers)]
            return (selected, eligible, []) if include_excluded else (selected, eligible)
        if value == "4":
            groups = sorted(episode_groups.items(), key=lambda item: (
                str(item[1][0].get("season") or ""),
                int(item[1][0].get("episode_number")) if str(item[1][0].get("episode_number", "")).isdigit() else 999999,
                candidate_title(item[1][0])))
            if not groups:
                print("실제 미디어 후보와 연결된 회차가 없습니다. 회차 페이지 스캔을 먼저 실행하세요.")
                continue
            print("\n[회차별 다운로드]")
            for gi, (key, items) in enumerate(groups, 1):
                c = sorted(items, key=candidate_priority)[0]
                print(f" {gi:>3}. 시즌 {c.get('season') or '-'} | {candidate_title(c)} | 미디어 후보 {len(items)}개")
            raw = input("다운로드할 회차 번호 (전체=all, 예: 1,3,5-8 / q=취소): ").strip().lower()
            if raw == "q":
                return (None, eligible, []) if include_excluded else (None, eligible)
            if raw == "all":
                chosen = list(range(1, len(groups)+1))
            else:
                try:
                    chosen_set = set()
                    for token in raw.split(","):
                        token = token.strip()
                        if not token: continue
                        if "-" in token:
                            a, b = [int(x) for x in token.split("-", 1)]
                            if a > b: raise ValueError
                            chosen_set.update(range(a, b+1))
                        else: chosen_set.add(int(token))
                    if not chosen_set or min(chosen_set) < 1 or max(chosen_set) > len(groups): raise ValueError
                    chosen = sorted(chosen_set)
                except ValueError:
                    print("번호 형식이 올바르지 않습니다.")
                    continue
            selected = [sorted(groups[n-1][1], key=candidate_priority)[0] for n in chosen]
            return (selected, eligible, []) if include_excluded else (selected, eligible)
        if value == "3":
            try:
                raw = input("제외할 번호 (예: 2,3,5 / q=취소): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print()
                return (None, eligible, []) if include_excluded else (None, eligible)
            if raw == "q":
                return (None, eligible, []) if include_excluded else (None, eligible)
            try:
                numbers = {int(x.strip()) for x in raw.split(",") if x.strip()}
                if not numbers or any(n < 1 or n > min(len(candidates), MAX_DISPLAY_CANDIDATES) for n in numbers):
                    raise ValueError
            except ValueError:
                print("목록에 표시된 번호를 쉼표로 구분해 입력하세요.")
                continue
            excluded = [c for i, c in enumerate(candidates, 1) if i in numbers and id(c) in eligible_ids]
            selected = [c for i, c in enumerate(candidates, 1) if i not in numbers and id(c) in eligible_ids]
            return (selected, eligible, excluded) if include_excluded else (selected, eligible)
        print("1, 2, 3, 4, 5 또는 q를 입력하세요.")


def output_folder_for(candidate, session_dir, index):
    site = safe_filename(candidate_site_label(candidate), "unknown-site")
    title = safe_filename(candidate_title(candidate, index), f"video-{index}")
    # Per-title folders prevent files from different sites/pages overwriting each other.
    session_name = safe_text(candidate.get("analysis_session")) or session_dir.name
    # Keep Windows paths short: title remains in the filename, not duplicated in folder + filename.
    identity = str(candidate.get("id") or candidate.get("url") or f"{site}:{index}")
    short_id = hashlib.sha1(identity.encode("utf-8", errors="replace")).hexdigest()[:8]
    folder = DOWNLOADS_ROOT / session_name / site / f"{title[:28]}_{index:03d}_{short_id}"
    folder.mkdir(parents=True, exist_ok=True)
    return folder, safe_filename(title, f"video-{index}")[:64]


def build_headers(url, candidate=None):
    observed = (candidate or {}).get("request_context") or {}
    headers = {
        "User-Agent": observed.get("user_agent") or (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/159.0.0.0 Safari/537.36"
        ),
        "Accept": (
            "video/mp4,video/webm,video/*;q=0.9,"
            "application/vnd.apple.mpegurl,*/*;q=0.8"
        ),
        "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    }

    # Reuse only non-secret request metadata observed for this candidate.
    # Cookie and Authorization values are deliberately never extracted/replayed.
    referer = observed.get("referer")
    origin = observed.get("origin")
    if referer and isinstance(referer, str) and referer.startswith(("http://", "https://")):
        headers["Referer"] = referer
    if origin and isinstance(origin, str) and origin.startswith(("http://", "https://")):
        headers["Origin"] = origin
    accept = observed.get("accept")
    if accept and isinstance(accept, str):
        headers["Accept"] = accept
    return headers


def validate_file(path, kind):
    """Apply format-aware checks; unknown containers are never auto-PASS."""
    if not path.exists() or path.stat().st_size <= 0:
        return False, "파일 크기가 0입니다."
    size = path.stat().st_size
    with path.open("rb") as f:
        head = f.read(min(1024 * 1024, size))
        if size > 1024 * 1024:
            f.seek(max(0, size - 1024 * 1024))
            tail = f.read(1024 * 1024)
        else:
            tail = head

    if kind == "DIRECT_MP4":
        if len(head) >= 8 and head[4:8] == b"ftyp" and (b"moov" in head + tail or b"moof" in head + tail):
            return True, "MP4 ftyp 및 moov/moof 구조 시그니처 확인"
        return False, "MP4 ftyp와 moov/moof 구조 시그니처를 모두 확인하지 못했습니다."
    if kind == "HLS_SEGMENT":
        if head[:1] == b"\x47":
            return True, "MPEG-TS sync byte 확인"
        return False, "MPEG-TS sync byte를 확인하지 못했습니다."
    if kind == "HLS_MANIFEST":
        if b"#EXTM3U" in head[:4096]:
            return True, "HLS #EXTM3U 확인"
        return False, "HLS manifest 형식을 확인하지 못했습니다."
    if kind in {"OTHER_VIDEO", "OTHER_MEDIA"}:
        if head.startswith(b"\x1aE\xdf\xa3"):
            return True, "EBML/WebM/Matroska signature 확인"
        if len(head) >= 8 and head[4:8] == b"ftyp" and (b"moov" in head + tail or b"moof" in head + tail):
            return True, "ISO-BMFF ftyp 및 moov/moof signature 확인"
        if len(head) >= 188 and all(head[i] == 0x47 for i in range(0, min(len(head), 5*188), 188)):
            return True, "MPEG-TS sync-byte pattern 확인"
        ffprobe = shutil.which("ffprobe")
        if ffprobe:
            try:
                proc = subprocess.run([ffprobe, "-v", "error", "-show_entries",
                    "stream=codec_type", "-of", "json", str(path)],
                    capture_output=True, text=True, timeout=30)
                streams = json.loads(proc.stdout or "{}").get("streams", [])
                if proc.returncode == 0 and any(x.get("codec_type") in {"video", "audio"} for x in streams):
                    return True, "ffprobe에서 미디어 스트림 확인"
            except Exception:
                pass
        return False, "수신 바이트는 있으나 지원되는 컨테이너/미디어 스트림 검증 근거가 없습니다."
    return False, "이 후보 유형에 대한 검증기가 없습니다."


def download_hls_candidate(candidate, session_dir, output_folder=None, output_title=None):
    """HLS VOD downloader; optionally uses scoped Chrome Beta cookies in memory only."""
    if output_folder is None:
        output_folder, inferred_title = output_folder_for(candidate, session_dir, 1)
        output_title = output_title or inferred_title
    output_title = safe_filename(output_title or candidate_title(candidate), "video")[:64]
    from hls_downloader import (download_hls, set_runtime_cookie_provider,
                                set_runtime_cancel_checker, set_runtime_cancel_requester)
    set_runtime_cancel_checker(_CANCEL_EVENT.is_set)
    set_runtime_cancel_requester(_CANCEL_EVENT.set)
    # Reuse the already-running Chrome Beta BrowserContext cookie jar when available.
    # Cookie values stay in process memory and are never persisted to reports.
    pw_runtime = None
    browser_runtime = None
    cookie_provider = None
    try:
        from playwright.sync_api import sync_playwright
        pw_runtime = sync_playwright().start()
        browser_runtime = pw_runtime.chromium.connect_over_cdp("http://127.0.0.1:9222")
        contexts = list(browser_runtime.contexts)
        if contexts:
            browser_context = contexts[0]
            def cookie_provider(target_url):
                rows = browser_context.cookies([target_url])
                return "; ".join(f"{x.get('name')}={x.get('value')}" for x in rows if x.get('name') and x.get('value') is not None)
            set_runtime_cookie_provider(cookie_provider)
    except Exception:
        # Standalone unauthenticated HTTP remains the fallback if Chrome is unavailable.
        cookie_provider = None
    session_name = safe_text(candidate.get("analysis_session")) or session_dir.name
    try:
        result = download_hls(
            candidate["url"],
            candidate.get("id") or "HLS_CANDIDATE",
            DOWNLOADS_ROOT,
            session_name,
            output_dir=output_folder,
            output_basename=output_title,
            source_metadata={
                "site": candidate_site_label(candidate),
                "page_title": candidate_title(candidate),
                "page_url": candidate.get("page_url"),
                "episode_id": candidate.get("episode_id"),
                "episode_title": candidate.get("episode_title"),
                "episode_number": candidate.get("episode_number"),
                "season": candidate.get("season"),
                "episode_mapping_status": candidate.get("episode_mapping_status"),
                "player_id": candidate.get("player_id"),
                "player_confidence": candidate.get("player_confidence"),
                "request_context": candidate.get("request_context"),
            },
        )
    finally:
        set_runtime_cookie_provider(None)
        set_runtime_cancel_checker(None)
        set_runtime_cancel_requester(None)
        # Stop this Playwright client connection; do not close the user's Chrome Beta process.
        if pw_runtime is not None:
            try: pw_runtime.stop()
            except Exception: pass
    print(f"\nHLS 결과: {result['result']['status']}")
    print(f"세그먼트: {result['result']['segments_downloaded']}/{result['result']['segments_total']}")
    print(f"받은 크기: {result['result']['bytes']:,} bytes")
    print(f"검증: {result['result'].get('validation') or '미확인'}")
    print(f"오류: {result['result']['error'] or '없음'}")
    print(f"결과 JSON: {output_folder / 'download_result.json'}")
    return result



def _range_probe(url, headers, timeout=30):
    """Probe ordinary HTTP byte-range support without credentials or retries."""
    probe_headers = dict(headers)
    probe_headers["Range"] = "bytes=0-0"
    request = urllib.request.Request(url, headers=probe_headers, method="GET")
    try:
        response = urllib.request.urlopen(request, timeout=timeout)
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403, 429):
            raise
        return None
    try:
        if response.getcode() != 206:
            return None
        content_range = response.headers.get("Content-Range", "")
        match = re.fullmatch(r"bytes\s+0-0/(\d+)", content_range.strip(), re.I)
        if not match:
            return None
        total = int(match.group(1))
        if total <= 1:
            return None
        return total
    finally:
        response.close()


def _download_range_part(url, headers, start, end, total, part_path, timeout=DOWNLOAD_SOCKET_TIMEOUT):
    _check_cancelled()
    part_headers = dict(headers)
    part_headers["Range"] = f"bytes={start}-{end}"
    request = urllib.request.Request(url, headers=part_headers, method="GET")
    with urllib.request.urlopen(request, timeout=min(timeout, DOWNLOAD_SOCKET_TIMEOUT)) as response:
        if response.getcode() != 206:
            raise RuntimeError(f"Range 요청 HTTP 206 필요, 실제 {response.getcode()}")
        raw = response.headers.get("Content-Range", "")
        match = re.fullmatch(r"bytes\s+(\d+)-(\d+)/(\d+)", raw.strip(), re.I)
        if not match:
            raise RuntimeError(f"Content-Range 누락/오류: {raw or 'missing'}")
        got_start, got_end, got_total = map(int, match.groups())
        if (got_start, got_end, got_total) != (start, end, total):
            raise RuntimeError(
                f"Content-Range 불일치: 기대 {start}-{end}/{total}, 실제 {raw}"
            )
        written = 0
        with part_path.open("wb") as out:
            while True:
                _check_cancelled()
                block = response.read(DOWNLOAD_CHUNK_SIZE)
                if not block:
                    break
                out.write(block)
                written += len(block)
                _progress_add(len(block), total, "RANGE")
        if written != end - start + 1:
            raise RuntimeError(
                f"Range 조각 크기 불일치: 기대 {end-start+1}, 실제 {written}"
            )
    return written


def download_direct_with_ranges(url, destination, headers, timeout=DOWNLOAD_SOCKET_TIMEOUT):
    """Download a public/authorized HTTP resource with verified resumable ranges.

    Resume state is local to the destination and is bound to the exact URL hash
    and server-reported total size. No Cookie or Authorization values are added.
    """
    import hashlib

    destination = Path(destination)
    partial = destination.with_suffix(destination.suffix + ".part")
    _check_cancelled()
    total_size = _range_probe(url, headers, timeout=min(timeout, DOWNLOAD_SOCKET_TIMEOUT))
    _progress_reset(destination.name, total_size)

    # Single-stream fallback supports HTTP Range resume when the server honors it.
    if total_size is None:
        offset = partial.stat().st_size if partial.exists() else 0
        request_headers = dict(headers)
        if offset:
            request_headers["Range"] = f"bytes={offset}-"
        request = urllib.request.Request(url, headers=request_headers, method="GET")
        with urllib.request.urlopen(request, timeout=min(timeout, DOWNLOAD_SOCKET_TIMEOUT)) as response:
            status = response.getcode()
            if offset and status == 206:
                raw = response.headers.get("Content-Range", "")
                match = re.fullmatch(r"bytes\s+(\d+)-(\d+)/(\d+|\*)", raw.strip(), re.I)
                if not match or int(match.group(1)) != offset:
                    raise RuntimeError(f"재개 Content-Range 불일치: {raw or 'missing'}")
                mode = "single-stream-resume"
                open_mode = "ab"
            else:
                # Server ignored Range or no partial existed: restart safely.
                if status not in (200, 206):
                    raise RuntimeError(f"전체 파일 요청 HTTP {status}")
                offset = 0
                mode = "single-stream-restart" if partial.exists() else "single-stream"
                open_mode = "wb"
            received = offset
            expected_transfer = None
            if response.headers.get("Content-Length"):
                expected_transfer = offset + int(response.headers["Content-Length"])
            with partial.open(open_mode) as out:
                while True:
                    _check_cancelled()
                    block = response.read(DOWNLOAD_CHUNK_SIZE)
                    if not block:
                        break
                    out.write(block)
                    received += len(block)
                    _progress_add(len(block), expected_transfer, "DIRECT")
        expected = None
        if response.headers.get("Content-Length"):
            expected = offset + int(response.headers["Content-Length"])
        if expected is not None and received != expected:
            raise RuntimeError(f"전체 파일 크기 불일치: 기대 {expected}, 실제 {received}")
        partial.replace(destination)
        _progress_finish()
        return {"bytes": received, "mode": mode, "connections": 1, "http_status": status,
                "resumed_from_bytes": offset}

    part_dir = destination.parent / (destination.name + ".ranges_tmp")
    part_dir.mkdir(parents=True, exist_ok=True)
    meta_path = part_dir / "resume.json"
    identity = hashlib.sha256(url.encode("utf-8", "replace")).hexdigest()
    old_meta = {}
    try:
        old_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    except Exception:
        old_meta = {}
    if old_meta.get("url_sha256") != identity or old_meta.get("total_size") != total_size:
        shutil.rmtree(part_dir, ignore_errors=True)
        part_dir.mkdir(parents=True, exist_ok=True)
    meta_path.write_text(json.dumps({"url_sha256": identity, "total_size": total_size,
                                     "chunk_size": DOWNLOAD_CHUNK_SIZE,
                                     "parallel_limit": MAX_PARALLEL_RANGES}, indent=2), encoding="utf-8")

    part_size = (total_size + MAX_PARALLEL_RANGES - 1) // MAX_PARALLEL_RANGES
    jobs = []
    completed = {}
    resumed_parts = 0
    for idx in range(MAX_PARALLEL_RANGES):
        start = idx * part_size
        if start >= total_size:
            break
        end = min(total_size - 1, start + part_size - 1)
        part_path = part_dir / f"part_{idx:02d}.bin"
        expected_len = end - start + 1
        if part_path.exists() and part_path.stat().st_size == expected_len:
            completed[idx] = expected_len
            resumed_parts += 1
        else:
            part_path.unlink(missing_ok=True)
            jobs.append((idx, start, end, part_path))

    def _retry_part(start, end, part_path):
        last_error = None
        for attempt in range(3):
            _check_cancelled()
            try:
                return _download_range_part(url, headers, start, end, total_size, part_path, timeout)
            except urllib.error.HTTPError as exc:
                last_error = exc
                if exc.code not in (500, 502, 503, 504) or attempt == 2:
                    raise
            except (urllib.error.URLError, TimeoutError, OSError, RuntimeError) as exc:
                last_error = exc
                if attempt == 2:
                    raise
            if _CANCEL_EVENT.wait(0.5 * (2 ** attempt)):
                raise DownloadCancelled("재시도 대기 중 사용자 중단")
        raise last_error

    if jobs:
        pool = ThreadPoolExecutor(max_workers=min(MAX_PARALLEL_RANGES, len(jobs)))
        futures = {pool.submit(_retry_part, start, end, part_path): (idx, part_path)
                   for idx, start, end, part_path in jobs}
        try:
            for future in as_completed(futures):
                _check_cancelled()
                idx, part_path = futures[future]
                completed[idx] = future.result()
        except KeyboardInterrupt:
            _CANCEL_EVENT.set()
            for future in futures:
                future.cancel()
            raise DownloadCancelled("Ctrl+C 사용자 중단")
        except DownloadCancelled:
            _CANCEL_EVENT.set()
            for future in futures:
                future.cancel()
            raise
        finally:
            pool.shutdown(wait=True, cancel_futures=True)

    if sum(completed.values()) != total_size:
        raise RuntimeError(f"병렬 다운로드 전체 크기 검증 실패: {sum(completed.values())}/{total_size}")
    print(f"\n[MERGING] {destination.name} | {len(completed)} range parts")
    with partial.open("wb") as out:
        for idx in range(len(completed)):
            _check_cancelled()
            part_path = part_dir / f"part_{idx:02d}.bin"
            expected_len = min(part_size, total_size - idx * part_size)
            if not part_path.exists() or part_path.stat().st_size != expected_len:
                raise RuntimeError(f"Range 조각 누락/크기 불일치: {idx}")
            with part_path.open("rb") as src:
                shutil.copyfileobj(src, out, length=DOWNLOAD_CHUNK_SIZE)
    if partial.stat().st_size != total_size:
        raise RuntimeError("병렬 다운로드 조립 후 파일 크기 불일치")
    partial.replace(destination)
    shutil.rmtree(part_dir, ignore_errors=True)
    _progress_finish()
    return {"bytes": total_size, "mode": "parallel-range-resume" if resumed_parts else "parallel-range",
            "connections": len(jobs), "range_parts": len(completed),
            "resumed_parts": resumed_parts}


def download_candidate(candidate, session_dir, index=1):
    _CANCEL_EVENT.clear()
    _progress_reset(candidate_title(candidate, index))
    url = candidate["url"]
    kind = candidate_kind(candidate)

    output_folder, output_title = output_folder_for(candidate, session_dir, index)
    if kind == "HLS_MANIFEST":
        return download_hls_candidate(candidate, session_dir, output_folder, output_title)
    if kind == "DASH_MANIFEST":
        from dash_downloader import (download_dash, set_runtime_cancel_checker,
                                     set_runtime_cancel_requester)
        set_runtime_cancel_checker(_CANCEL_EVENT.is_set)
        set_runtime_cancel_requester(_CANCEL_EVENT.set)
        try:
            result = download_dash(
                url, candidate.get("id") or "DASH_CANDIDATE", output_folder,
                output_title, source_metadata={
                    "site": candidate_site_label(candidate),
                    "page_title": candidate_title(candidate),
                    "page_url": candidate.get("page_url"),
                    "player_id": candidate.get("player_id"),
                    "request_context": candidate.get("request_context") or {},
                })
        finally:
            set_runtime_cancel_checker(None)
            set_runtime_cancel_requester(None)
        print(f"\nDASH 결과: {result['result']['status']}")
        print(f"트랙: {result['result'].get('tracks_downloaded', 0)}")
        print(f"결과 JSON: {output_folder / 'download_result.json'}")
        return result

    if not is_http_url(url):
        raise ValueError("HTTP/HTTPS URL이 아닙니다.")

    candidate_id = candidate["id"] or "UNKNOWN_CANDIDATE"
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id)

    folder = output_folder

    filename = output_title + "." + get_extension(url, candidate["mime"])
    if filename in ("", ".", ".."):
        filename = f"download.{get_extension(url, candidate['mime'])}"

    destination = folder / filename
    result_path = folder / "download_result.json"

    headers = build_headers(url, candidate)

    print()
    print("---------------- 다운로드 테스트 시작 ----------------")
    print(f"사이트    : {candidate_site_label(candidate)}")
    print(f"영상 제목 : {candidate_title(candidate, index)}")
    print(f"원본 페이지: {candidate.get('page_url') or '미확인'}")
    print(f"Candidate : {candidate_id}")
    print(f"Type      : {kind_label(kind)}")
    print(f"URL       : {url}")
    print(f"병렬 구간 : 최대 {MAX_PARALLEL_RANGES}개 (서버 Range 지원 확인 시)")
    print("재시도    : 일시적 연결 오류 및 HTTP 5xx 최대 2회")
    print("Cookie    : 직접/DASH 미전달; HLS는 URL 범위 일치 시 메모리에서만 사용")
    print("Authorization: 실제 값 저장/재전달 안 함")
    print("403/429   : 자동 재시도하지 않고 요청 맥락 차이 기록")
    print("500/502/503/504: 최대 2회 재시도")
    print(f"저장 위치: {destination}")
    print(f"[WAITING] {filename} | {kind_label(kind)}")

    start = time.perf_counter()
    result = {
        "schema": "VideoInspector V3 download_test_v43",
        "session": safe_text(candidate.get("analysis_session")) or session_dir.name,
        "candidate": candidate,
        "source_site": candidate_site_label(candidate),
        "page_title": candidate_title(candidate, index),
        "page_url": candidate.get("page_url"),
        "episode": {
            "episode_id": candidate.get("episode_id"),
            "season": candidate.get("season"),
            "episode_number": candidate.get("episode_number"),
            "episode_title": candidate.get("episode_title"),
            "mapping_status": candidate.get("episode_mapping_status"),
        },
        "test_policy": {
            "connections": MAX_PARALLEL_RANGES,
            "parallel_range_limit": MAX_PARALLEL_RANGES,
            "range_requests_only_when_advertised_and_verified": True,
            "retries": 2,
            "retry_policy": "HTTP 5xx 및 일시적 연결 오류만 지수 대기 후 재시도; 401/403/404/429는 재시도하지 않음",
            "cookie_sent": False,
            "observed_referer_reused": bool(headers.get("Referer")),
            "observed_origin_reused": bool(headers.get("Origin")),
            "authorization_sent": False,
            "browser_cookie_observed": bool((candidate.get("request_context") or {}).get("cookie_present")),
            "browser_cookie_names": (candidate.get("request_context") or {}).get("cookie_names", []),
            "credential_values_persisted": False,
            "vpn_control": False,
            "proxy_control": False,
        },
        "request": {
            "url": url,
            "headers": headers,
            "request_context": summarize_headers(headers),
        },
        "request_context_comparison": compare_context_summaries(candidate.get("request_context"), headers),
        "result": {
            "status": "DOWNLOAD_FAILED",
            "http": None,
            "bytes": 0,
            "elapsed_seconds": None,
            "average_bytes_per_second": None,
            "file_check": None,
            "validation": None,
            "whole_file_playback_tested": False,
            "output_path": str(destination),
            "error": None,
        },
    }

    try:
        transfer = None
        retry_log = []
        for attempt in range(3):
            try:
                transfer = download_direct_with_ranges(url, destination, headers, timeout=90)
                retry_log.append({"attempt": attempt + 1, "outcome": "SUCCESS"})
                break
            except urllib.error.HTTPError as retry_exc:
                retry_log.append({"attempt": attempt + 1, "http": retry_exc.code, "error": str(retry_exc)})
                if retry_exc.code not in (500, 502, 503, 504) or attempt >= 2:
                    raise
            except urllib.error.URLError as retry_exc:
                retry_log.append({"attempt": attempt + 1, "error": str(retry_exc.reason)})
                if attempt >= 2:
                    raise
            if attempt < 2 and _CANCEL_EVENT.wait(1.5 * (2 ** attempt)):
                raise DownloadCancelled("재시도 대기 중 사용자 중단")
        result["result"]["retry_history"] = retry_log
        total = transfer["bytes"]
        result["result"]["http"] = 206 if transfer["mode"] == "parallel-range" else transfer.get("http_status", 200)
        result["result"]["transfer_mode"] = transfer["mode"]
        result["result"]["connections_used"] = transfer["connections"]
        result["result"]["range_parts"] = transfer.get("range_parts", 0)

        elapsed = max(time.perf_counter() - start, 0.000001)
        speed = total / elapsed

        result["result"]["bytes"] = total
        result["result"]["elapsed_seconds"] = round(elapsed, 6)
        result["result"]["average_bytes_per_second"] = round(speed, 2)

        print(f"[VERIFY] {destination}")
        valid, validation_message = validate_file(destination, kind)
        result["result"]["file_check"] = "OK" if valid else "FAILED"
        result["result"]["validation"] = validation_message

        if total > 0 and valid:
            result["result"]["status"] = "DOWNLOAD_SUCCESS"
        else:
            result["result"]["status"] = "DOWNLOADED_VALIDATION_UNCONFIRMED" if total > 0 else "DOWNLOAD_FAILED"
            result["result"]["error"] = validation_message

    except urllib.error.HTTPError as exc:
        result["result"]["http"] = exc.code

        if exc.code in (403, 429):
            result["result"]["status"] = "DOWNLOAD_BLOCKED"
        elif exc.code in (500, 502, 503, 504):
            result["result"]["status"] = "DOWNLOAD_SERVER_ERROR"
        else:
            result["result"]["status"] = "DOWNLOAD_HTTP_ERROR"

        result["result"]["error"] = f"HTTP {exc.code}: {exc.reason}"
        result["result"]["failure_class"] = {
            401: "AUTHENTICATION_REQUIRED", 403: "ACCESS_FORBIDDEN",
            404: "URL_NOT_FOUND_OR_EXPIRED", 429: "RATE_LIMITED",
            500: "SERVER_ERROR", 502: "BAD_GATEWAY",
            503: "SERVICE_UNAVAILABLE", 504: "GATEWAY_TIMEOUT"
        }.get(exc.code, "HTTP_ERROR")
        if exc.code == 403:
            result["result"]["diagnosis"] = "HTTP 403. 브라우저 요청에서 Cookie/Referer/Origin 등이 관측됐는지와 별도 요청의 차이를 함께 기록했으나, 실제 거부 원인은 서버 정책·URL 만료·세션 조건 등 추가 근거 없이는 확정할 수 없음. 인증정보 값의 추출·재전달은 수행하지 않음."
            result["result"]["possible_context_causes"] = [x["field"] for x in result["request_context_comparison"].get("differences", [])]
        elif exc.code == 401:
            result["result"]["diagnosis"] = "인증 필요. 브라우저 세션 자격 증명을 자동 전달하지 않으므로 수동 확인 필요."
        elif exc.code == 429:
            result["result"]["diagnosis"] = "요청 제한. 자동 재시도하지 않음."

    except DownloadCancelled as exc:
        result["result"]["status"] = "CANCELLED"
        result["result"]["error"] = str(exc)
        if destination.exists():
            try:
                result["result"]["bytes"] = destination.stat().st_size
            except OSError:
                pass
        print("\n사용자 중단 요청을 반영했습니다.")
    except KeyboardInterrupt:
        _CANCEL_EVENT.set()
        result["result"]["status"] = "CANCELLED"
        result["result"]["error"] = "사용자에 의해 다운로드 테스트가 중단되었습니다."

        if destination.exists():
            try:
                result["result"]["bytes"] = destination.stat().st_size
            except OSError:
                pass

        result["result"]["elapsed_seconds"] = round(
            time.perf_counter() - start, 6
        )

        print()
        print("사용자에 의해 다운로드 테스트가 중단되었습니다.")

    except urllib.error.URLError as exc:
        result["result"]["status"] = "DOWNLOAD_CONNECTION_ERROR"
        result["result"]["error"] = str(exc.reason)
        result["result"]["failure_class"] = "NETWORK_OR_DNS_ERROR"
        result["result"]["diagnosis"] = "연결/DNS/타임아웃 계열 오류. 원인 세부정보는 예외 reason을 확인해야 함."

    except Exception as exc:
        result["result"]["error"] = f"{type(exc).__name__}: {exc}"
        result["result"]["failure_class"] = "UNCLASSIFIED_TRANSFER_OR_VALIDATION_ERROR"
        result["result"]["diagnosis"] = "자동 분류 근거 부족. 원본 예외와 전송 단계 기록을 확인해야 함."

    finally:
        elapsed = max(time.perf_counter() - start, 0.000001)
        result["result"]["elapsed_seconds"] = round(elapsed, 6)

        if result["result"]["bytes"] and not result["result"]["average_bytes_per_second"]:
            result["result"]["average_bytes_per_second"] = round(
                result["result"]["bytes"] / elapsed, 2
            )

        # V56 SmartMerge diagnostics: inspect any retained segment workspace
        # without deleting or reordering source fragments.
        try:
            segment_root = destination.parent / "segments_tmp"
            if segment_root.exists():
                from smart_merge import write_merge_audit
                audit_path, audit = write_merge_audit(session_dir, list(segment_root.rglob("*")))
                result["result"]["smartmerge_audit"] = str(audit_path)
                result["result"]["smartmerge_fragment_count"] = audit["fragment_count"]
            if result["result"].get("status") == "DOWNLOAD_SUCCESS" and destination.exists():
                from smart_merge import validate_with_ffmpeg
                validation_path = result_path.with_name(result_path.stem + "_media_validation.json")
                structural = validate_with_ffmpeg(destination, validation_path, decode=False)
                result["result"]["structural_validation"] = structural
        except Exception as smart_exc:
            result["result"]["smartmerge_diagnostic_error"] = f"{type(smart_exc).__name__}: {smart_exc}"

        with result_path.open("w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

    print()
    print("---------------- 테스트 완료 ----------------")
    print(f"최종 결과 : {result['result']['status']}")
    print(f"HTTP       : {display_value(result['result']['http'])}")
    print(f"받은 크기  : {result['result']['bytes']:,} bytes")

    speed = result["result"]["average_bytes_per_second"]
    if speed is not None:
        print(f"평균 속도  : {speed:,.0f} B/s")

    print(f"파일 검사  : {display_value(result['result']['file_check'])}")
    if result["result"]["validation"]:
        print(f"파일 검증  : {result['result']['validation']}")
    print(f"결과 JSON  : {result_path}")
    print()

    return result


def _write_candidate_pipeline_audit(session_dir, analysis_data, accepted_candidates, reason=None):
    """Explain whether media-like evidence was rejected before the downloader picker."""
    from collections import Counter
    inspected = []
    accepted = []
    media_signals = Counter()
    url_count = 0
    def walk(value):
        if isinstance(value, dict):
            url = value.get("url") or value.get("media_url") or value.get("request_url") or value.get("source_url")
            mime = normalize_mime(value.get("mime") or value.get("mime_type") or value.get("content_type"))
            if url:
                url_count_local = True
                inspected.append(value)
                if is_http_url(url):
                    if mime.startswith(("video/", "audio/")) or mime in HLS_MIMES or "dash+xml" in mime:
                        media_signals["http_url_with_media_mime"] += 1
                    if any(x in str(url).lower() for x in (".m3u8", ".mpd", ".mp4", ".webm", ".ts", ".m4s")):
                        media_signals["http_url_with_media_extension"] += 1
                    if looks_like_candidate(value):
                        accepted.append(value)
                    else:
                        media_signals["url_object_rejected_by_candidate_rule"] += 1
                else:
                    media_signals["non_http_or_invalid_url"] += 1
            for child in value.values():
                if isinstance(child, (dict, list)):
                    walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)
    walk(analysis_data)
    event_types = Counter()
    raw_event_count = 0
    pipeline = Counter()
    site_evidence = Counter()
    for path in session_dir.rglob("events_*.jsonl"):
        try:
            with path.open("r", encoding="utf-8") as stream:
                for line in stream:
                    try: event = json.loads(line)
                    except json.JSONDecodeError: continue
                    raw_event_count += 1
                    event_type = str(event.get("type") or event.get("event_type") or "UNKNOWN")
                    event_types[event_type] += 1
                    data = event.get("data") if isinstance(event.get("data"), dict) else event
                    resource = safe_text(data.get("resource_type") or data.get("resourceType")).lower()
                    mime_event = normalize_mime(data.get("mime") or data.get("mime_type") or data.get("content_type"))
                    event_url = safe_text(data.get("url") or data.get("request_url"))
                    page_url = safe_text(data.get("page_url") or data.get("page_url_at_event") or data.get("frame_url"))
                    if "REQUEST" in event_type: pipeline["network_request_events"] += 1
                    if "RESPONSE" in event_type: pipeline["network_response_events"] += 1
                    if "FAILED" in event_type: pipeline["network_failed_events"] += 1
                    if resource in {"media", "video", "audio"}: pipeline["browser_media_resource_events"] += 1
                    if mime_event.startswith(("video/", "audio/")) or mime_event in HLS_MIMES or "dash+xml" in mime_event:
                        pipeline["media_mime_events"] += 1
                    if event_url and is_http_url(event_url) and not any(ext in event_url.lower() for ext in (".m3u8",".mpd",".mp4",".webm",".ts",".m4s")) and resource in {"media","video","audio"}:
                        pipeline["extensionless_media_url_events"] += 1
                    try:
                        host = (urlsplit(page_url).hostname or "").lower()
                        if host: site_evidence[host] += 1
                    except Exception: pass
        except OSError:
            continue
    def safe_url(value):
        try:
            parts = urlsplit(str(value or ""))
            return urlunsplit((parts.scheme, parts.netloc, parts.path, "[query-redacted]" if parts.query else "", ""))
        except Exception:
            return ""
    payload = {
        "schema": "VideoInspector V3 candidate pipeline audit v1",
        "session": session_dir.name,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "analysis_objects_with_url": len(inspected),
        "analysis_objects_passing_candidate_rule": len(accepted),
        "downloader_candidates_after_source_merge": len(accepted_candidates),
        "raw_event_count": raw_event_count,
        "raw_event_types": dict(event_types),
        "media_signal_counts": dict(media_signals),
        "pipeline_stage_counts": dict(pipeline),
        "page_site_event_counts": dict(site_evidence),
        "candidate_stage_status": {
            "network_observation": "OBSERVED" if raw_event_count else "NO_RAW_EVENTS",
            "media_classification": "OBSERVED" if media_signals or pipeline.get("browser_media_resource_events") or pipeline.get("media_mime_events") else "NO_MEDIA_EVIDENCE",
            "candidate_extraction": "CANDIDATES_FOUND" if accepted else "NO_ANALYSIS_OBJECT_PASSED",
            "downloader_queue": "CANDIDATES_READY" if accepted_candidates else "EMPTY",
        },
        "not_available_reason": reason,
        "examples": [{"url": safe_url(x.get("url") or x.get("media_url") or x.get("request_url") or x.get("source_url")),
                      "mime": normalize_mime(x.get("mime") or x.get("mime_type") or x.get("content_type")),
                      "category": x.get("category"), "status": x.get("status") or x.get("download_status")}
                     for x in inspected[:30]],
        "interpretation": "이 감사는 분석 결과에서 후보 추출 규칙이 통과/탈락한 흔적을 보여줍니다. RAW 이벤트에 미디어 본문이 저장되었다는 뜻은 아닙니다."
    }
    out = session_dir / "analysis" / "candidate_pipeline_audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return out, payload




def _raw_event_media_candidates(session_dir):
    """Recover media candidates directly from RAW request/response pairs.

    This closes the gap where analyze_results has not promoted an extensionless
    CDN URL into analysis.json. A browser-observed media resource plus a
    successful response or media MIME/size evidence is required.
    """
    requests_by_id = {}
    responses_by_id = {}
    for path in Path(session_dir).rglob("events_*.jsonl"):
        try:
            with path.open("r", encoding="utf-8") as stream:
                for line in stream:
                    try: event = json.loads(line)
                    except json.JSONDecodeError: continue
                    typ = str(event.get("event_type") or event.get("type") or "").upper()
                    data = event.get("data") if isinstance(event.get("data"), dict) else event
                    rid = data.get("request_id") or data.get("requestId")
                    if not rid: continue
                    if "REQUEST" in typ and "FAILED" not in typ:
                        requests_by_id[rid] = data
                    elif "RESPONSE" in typ:
                        responses_by_id[rid] = data
        except OSError:
            continue

    found=[]
    for rid, req in requests_by_id.items():
        resp=responses_by_id.get(rid,{})
        url=req.get("url") or resp.get("url")
        if not is_http_url(url): continue
        resource=safe_text(req.get("resource_type") or req.get("resourceType")).lower()
        mime=normalize_mime(resp.get("mime_type") or resp.get("content_type") or resp.get("mime"))
        try: status=int(resp.get("status") or resp.get("status_code") or 0)
        except (TypeError,ValueError): status=0
        try: size=int(resp.get("content_length") or resp.get("size") or 0)
        except (TypeError,ValueError): size=0
        low=url.lower()
        extension_signal=any(x in low for x in (".m3u8",".mpd",".mp4",".webm",".ts",".m4s",".mp3",".aac"))
        media_mime=mime.startswith(("video/","audio/")) or mime in HLS_MIMES or "dash+xml" in mime
        resource_signal=resource in {"media","video","audio"}
        if not (extension_signal or media_mime or (resource_signal and (200 <= status < 400 or size > 0))):
            continue
        if status and not (200 <= status < 400):
            continue
        page_url=req.get("page_url") or req.get("page_url_at_event") or resp.get("page_url")
        frame_url=req.get("frame_url") or req.get("frame_url_at_event")
        item={"url":url,"mime":mime,"category":"MEDIA_MANIFEST" if ".m3u8" in low or mime in HLS_MIMES or ".mpd" in low or "dash+xml" in mime else ("MEDIA_FILE" if any(x in low for x in (".mp4",".webm")) else "MEDIA_DATA"),
              "status":"DIRECT_CANDIDATE","status_code":status or None,"content_length":size or None,
              "resource_type":resource,"request_id":rid,"page_url":page_url,"frame_url":frame_url,
              "page_title":req.get("page_title") or resp.get("page_title"),
              "request_context":req.get("request_context") if isinstance(req.get("request_context"),dict) else {},
              "candidate_origin":"RAW_REQUEST_RESPONSE_CORRELATION",
              "player_relation":{"confidence":"OBSERVED_RESOURCE_CONTEXT" if resource_signal else "NETWORK_EVIDENCE_ONLY"}}
        found.append(item)
    return found


def _load_all_session_candidates():
    """Load candidate records from every analysis session, not only the newest."""
    session_dirs = all_session_dirs()
    all_candidates = {}
    usable_sessions = []
    skipped = []

    for session_dir in session_dirs:
        try:
            analysis_file, data = load_analysis(session_dir)
        except (OSError, json.JSONDecodeError, FileNotFoundError) as exc:
            skipped.append((session_dir.name, str(exc)))
            continue

        candidates = collect_candidates(data)
        # V56: fall back to authoritative RAW request/response pairs. This is
        # especially important for extensionless media URLs missed by analysis.
        raw_candidates = _raw_event_media_candidates(session_dir)
        if raw_candidates:
            merged_raw = {_canonical_media_url(x["url"]): x for x in candidates}
            for raw_item in raw_candidates:
                key = _canonical_media_url(raw_item["url"])
                if key in merged_raw:
                    merged_raw[key] = _merge_candidate_metadata(merged_raw[key], raw_item)
                else:
                    merged_raw[key] = raw_item
            candidates = sorted(merged_raw.values(), key=candidate_priority)
        # Add media URLs observed while the user inspected individual episode pages.
        episode_scan_file = session_dir / "analysis" / "episode_media_scan.json"
        if episode_scan_file.exists():
            try:
                scan_payload = json.loads(episode_scan_file.read_text(encoding="utf-8"))
                raw_items = scan_payload.get("items", [])
                scan_candidates = collect_candidates(raw_items)
                raw_by_url = {_canonical_media_url(x.get("url")): x for x in raw_items if isinstance(x, dict) and x.get("url")}
                for item in scan_candidates:
                    raw_item = raw_by_url.get(_canonical_media_url(item.get("url")), {})
                    for field in ("episode_id", "episode_title", "episode_number", "season", "episode_url", "episode_mapping_status"):
                        if raw_item.get(field) not in (None, ""):
                            item[field] = raw_item[field]
                    if not item.get("episode_id"):
                        import hashlib
                        identity = item.get("episode_url") or item.get("page_url") or item.get("url")
                        item["episode_id"] = "EP_SCAN_" + hashlib.sha1(str(identity).encode("utf-8")).hexdigest()[:8]
                    item["episode_mapping_status"] = item.get("episode_mapping_status") or "DIRECT_PAGE_SCAN"
                    item["episode_url"] = item.get("episode_url") or item.get("page_url")
                candidates.extend(scan_candidates)
            except (OSError, json.JSONDecodeError, TypeError) as exc:
                print(f"주의: {session_dir.name} episode_media_scan.json 읽기 실패: {exc}")
        trace_file = session_dir / "analysis" / "player_source_trace.json"
        if trace_file.exists():
            try:
                trace_data = json.loads(trace_file.read_text(encoding="utf-8"))
                trace_candidates = collect_candidates(trace_data.get("primary_video_candidates", []))
                merged_local = {_canonical_media_url(x["url"]): x for x in candidates}
                for item in trace_candidates:
                    key = _canonical_media_url(item["url"])
                    if key in merged_local:
                        merged_local[key] = _merge_candidate_metadata(merged_local[key], item)
                    else:
                        merged_local[key] = item
                candidates = sorted(merged_local.values(), key=candidate_priority)
            except (OSError, json.JSONDecodeError, TypeError) as exc:
                print(f"주의: {session_dir.name} player_source_trace.json 읽기 실패: {exc}")

        # Attach episode identity only after all media sources for this session are merged.
        try:
            from episode_manager import attach_episode_metadata, write_episode_catalog
            _, episode_rows, mapped_rows = attach_episode_metadata(session_dir, candidates)
            if episode_rows:
                catalog_path, catalog_payload = write_episode_catalog(session_dir, candidates)
                print(f"회차 카탈로그: {catalog_payload['episode_count']}개 | 미디어 연결 {catalog_payload['mapped_episode_count']}개 | 미연결 {catalog_payload['unmapped_episode_count']}개")
                print(f"회차 목록 저장: {catalog_path}")
        except Exception as exc:
            print(f"주의: {session_dir.name} 회차 연결 실패: {type(exc).__name__}: {exc}")

        try:
            audit_path, audit_payload = _write_candidate_pipeline_audit(
                session_dir, data, candidates, reason="다운로드 후보 없음" if not candidates else None)
            print(f"후보 추출 감사 기록: {audit_path} | 분석 객체={audit_payload['analysis_objects_with_url']} | 규칙 통과={audit_payload['analysis_objects_passing_candidate_rule']} | 최종 후보={len(candidates)}")
        except Exception as audit_exc:
            print(f"후보 추출 감사 기록 생성 실패: {type(audit_exc).__name__}: {audit_exc}")

        if not candidates:
            skipped.append((session_dir.name, "다운로드 후보 없음"))
            continue

        usable_sessions.append(session_dir)
        for candidate in candidates:
            candidate["analysis_session"] = session_dir.name
            candidate["analysis_file"] = str(analysis_file)
            candidate["session_refs"] = [session_dir.name]
            # A URL may be repeated across sessions. Consolidate identical URLs,
            # but preserve every originating session and page for audit.
            key = _canonical_media_url(candidate["url"])
            if key in all_candidates:
                existing = all_candidates[key]
                merged = _merge_candidate_metadata(existing, candidate)
                merged["session_refs"] = sorted(set(existing.get("session_refs", [])) | set(candidate.get("session_refs", [])))
                merged["analysis_session"] = candidate.get("analysis_session") or existing.get("analysis_session")
                # Keep the newest source session as the default output location;
                # full provenance remains in session_refs.
                merged["analysis_file"] = candidate.get("analysis_file") or existing.get("analysis_file")
                all_candidates[key] = merged
            else:
                all_candidates[key] = candidate

    result = sorted(all_candidates.values(), key=candidate_priority)
    return session_dirs, usable_sessions, skipped, result


def _main():
    print("=" * 78)
    print("          VideoInspector V3 - Download Manager V43")
    print("       Cooperative cancellation / live progress / persistent selection menu")
    print("=" * 78)
    try:
        session_dirs, usable_sessions, skipped, candidates = _load_all_session_candidates()
        print(f"검색한 분석 세션 : {len(session_dirs)}개")
        print(f"후보가 있는 세션 : {len(usable_sessions)}개")
        print(f"통합 다운로드 후보: {len(candidates)}개")
        if skipped:
            print("후보 미확인/제외 세션:")
            for name, reason in skipped:
                print(f"  - {name}: {reason}")
        if not candidates:
            print("전체 분석 세션에서 다운로드 테스트 후보를 찾지 못했습니다.")
            return 1

        protection_json, protection_text, protection_rows = write_protection_preflight_report(candidates)
        detail_json, detail_text = write_candidate_details_report(candidates)
        print_candidate_summary(candidates)
        print(f"보호 방식 사전진단 JSON: {protection_json}")
        print(f"보호 방식 사전진단 TXT : {protection_text}")
        print(f"상세 후보 정보 저장: {detail_json}")
        print(f"상세 텍스트 기록 저장: {detail_text}")
        print("\n[보호 방식 사전진단 요약]")
        for i, row in enumerate(protection_rows[:MAX_DISPLAY_CANDIDATES], 1):
            print(f"[{i}] {row['site']} | {row['page_title']} | {row['encryption']} | {row['download_assessment']}")

        batch_number = 0
        while True:
            selected_items, eligible, excluded_items = choose_action(candidates, include_excluded=True)
            if selected_items is None:
                print("다운로드 메뉴를 종료합니다.")
                return 0
            batch_number += 1
            results = []
            result_candidates = []
            for excluded in excluded_items:
                result_candidates.append(excluded)
                results.append({"result": {"status": "SKIPPED_BY_USER", "bytes": 0,
                                           "error": "사용자가 선택 메뉴에서 제외한 후보"}})
                print(f"[SKIPPED_BY_USER] {candidate_title(excluded)}")

            for index, selected in enumerate(selected_items, 1):
                print("\n" + "=" * 78)
                print(f"다운로드 진행: {index}/{len(selected_items)}")
                print(f"분석 출처 세션: {', '.join(selected.get('session_refs', [])) or selected.get('analysis_session', '미확인')}")
                print("=" * 78)
                source_session_name = safe_text(selected.get("analysis_session"))
                source_session = RESULTS_ROOT / source_session_name if source_session_name else latest_session_dir()
                try:
                    result = download_candidate(selected, source_session, index=index)
                except KeyboardInterrupt:
                    _CANCEL_EVENT.set()
                    result = {"result": {"status": "CANCELLED", "error": "Ctrl+C 사용자 중단", "bytes": 0}}
                except Exception as exc:
                    result = {"result": {"status": "DOWNLOAD_FAILED", "error": f"{type(exc).__name__}: {exc}"}}
                    print(f"후보 처리 오류: {result['result']['error']}")
                result_candidates.append(selected)
                results.append(result)
                print(f"후보 결과: {result.get('result', {}).get('status', 'UNKNOWN')}")
                if result.get("result", {}).get("status") == "CANCELLED":
                    print("중단 요청에 따라 나머지 후보는 시작하지 않습니다.")
                    break

            success_count = sum(1 for r in results if r.get("result", {}).get("status") == "DOWNLOAD_SUCCESS")
            skipped_count = sum(1 for r in results if r.get("result", {}).get("status") == "SKIPPED_BY_USER")
            print("\n" + "=" * 78)
            print(f"이번 처리: {len(results)}개 | 성공: {success_count}개 | 사용자 제외: {skipped_count}개 | 기타/실패/중단: {len(results)-success_count-skipped_count}개")
            batch_summary = {
                "schema": "VideoInspector V3 download batch summary v43",
                "batch_number": batch_number,
                "sessions_scanned": [p.name for p in session_dirs],
                "sessions_with_candidates": [p.name for p in usable_sessions],
                "candidate_count": len(selected_items),
                "excluded_by_user_count": skipped_count,
                "success_count": success_count,
                "other_or_failed_count": len(results) - success_count - skipped_count,
                "items": [
                    {
                        "site": candidate_site_label(result_candidates[i]),
                        "page_title": candidate_title(result_candidates[i], i + 1),
                        "page_url": result_candidates[i].get("page_url"),
                        "media_host": host_from_url(result_candidates[i].get("url", "")),
                        "media_url": result_candidates[i].get("url"),
                        "analysis_session": result_candidates[i].get("analysis_session"),
                        "source_sessions": result_candidates[i].get("session_refs", []),
                        "status": r.get("result", {}).get("status", "UNKNOWN"),
                        "output_path": r.get("result", {}).get("output_path"),
                        "bytes": r.get("result", {}).get("bytes", 0),
                        "error": r.get("result", {}).get("error"),
                    }
                    for i, r in enumerate(results)
                ],
            }
            batch_root = DOWNLOADS_ROOT / "_batches"
            batch_root.mkdir(parents=True, exist_ok=True)
            stamp = time.strftime("%y%m%d_%H%M%S")
            batch_path = batch_root / f"download_batch_{stamp}_{batch_number:02d}.json"
            batch_path.write_text(json.dumps(batch_summary, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"일괄 결과 요약: {batch_path}")

            refreshed = []
            for session_name in sorted({safe_text(x.get("analysis_session")) for x in result_candidates if x.get("analysis_session")}):
                analysis_dir = RESULTS_ROOT / session_name / "analysis"
                if analysis_dir.exists():
                    try:
                        from quality_center import build_quality_report
                        q = build_quality_report(analysis_dir, DOWNLOADS_ROOT)
                        refreshed.append({"session": session_name, "review_count": q["summary"].get("review_count"),
                                          "download_failure_count": q["summary"].get("download_failure_count")})
                    except Exception as qexc:
                        refreshed.append({"session": session_name, "error": f"{type(qexc).__name__}: {qexc}"})
            if refreshed:
                print("품질 검증 페이지 갱신:")
                for row in refreshed:
                    print(f"  - {row}")
            print(f"저장 위치: {DOWNLOADS_ROOT}")
            print("같은 후보 목록으로 돌아갑니다. 종료하려면 [Q]를 선택하세요.")
    except KeyboardInterrupt:
        _CANCEL_EVENT.set()
        print("\n사용자에 의해 프로그램이 중단되었습니다.")
        return 130
    except Exception as exc:
        print(f"다운로드 테스트 실행 오류: {type(exc).__name__}: {exc}")
        return 1


def main():
    # Each downloader invocation receives its own RAW / ANALYSIS / SUMMARY folder.
    started = datetime.now(timezone.utc)
    run_id = uuid.uuid4().hex[:8]
    run_dir = DOWNLOAD_RUNS_ROOT / f"download_{started.strftime('%Y%m%d_%H%M%S')}_{run_id}"
    raw_dir = run_dir / "RAW"
    analysis_dir = run_dir / "ANALYSIS"
    summary_dir = run_dir / "SUMMARY"
    raw_dir.mkdir(parents=True, exist_ok=True)
    analysis_dir.mkdir(parents=True, exist_ok=True)
    summary_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "module": "DOWNLOADER",
        "run_id": run_id,
        "started_at_utc": started.isoformat(),
        "project_root": str(PROJECT_ROOT),
        "analysis_results_root": str(RESULTS_ROOT),
        "downloads_root": str(DOWNLOADS_ROOT),
        "status": "RUNNING",
    }
    (run_dir / "session_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    log = CommandLog(raw_dir, filename_prefix="download_console")
    session_dirs = []
    return_code = 1
    try:
        try:
            session_dirs = all_session_dirs()
        except Exception:
            pass
        result = _main()
        return_code = int(result or 0)
        return return_code
    except KeyboardInterrupt:
        return_code = 130
        raise
    except Exception:
        return_code = 1
        raise
    finally:
        log_path = log.finalize(session_dirs)
        ended = datetime.now(timezone.utc)
        try:
            candidate_sessions = []
            for session in session_dirs:
                row = {"session": session.name, "has_media_analysis": False, "candidate_count": None}
                try:
                    _, payload = load_analysis(session)
                    row["has_media_analysis"] = True
                    candidates = payload.get("candidates", []) if isinstance(payload, dict) else []
                    row["candidate_count"] = len(candidates) if isinstance(candidates, list) else None
                except Exception as exc:
                    row["load_error"] = f"{type(exc).__name__}: {exc}"
                candidate_sessions.append(row)
            analysis_payload = {
                "run_id": run_id,
                "analyzed_at_utc": ended.isoformat(),
                "source_analysis_sessions": candidate_sessions,
                "source_session_count": len(session_dirs),
            }
            (analysis_dir / "run_analysis.json").write_text(
                json.dumps(analysis_payload, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            manifest.update({
                "ended_at_utc": ended.isoformat(),
                "status": "COMPLETED" if return_code == 0 else ("CANCELLED" if return_code == 130 else "ERROR"),
                "return_code": return_code,
                "console_log": str(log_path) if log_path else None,
            })
            (run_dir / "session_manifest.json").write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            summary_payload = {
                "module": "DOWNLOADER",
                "run_id": run_id,
                "status": manifest["status"],
                "return_code": return_code,
                "source_session_count": len(session_dirs),
                "run_directory": str(run_dir),
                "downloads_directory": str(DOWNLOADS_ROOT),
                "started_at_utc": started.isoformat(),
                "ended_at_utc": ended.isoformat(),
            }
            (summary_dir / "summary.json").write_text(
                json.dumps(summary_payload, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            print(f"다운로드 실행 기록 저장: {run_dir}")
        except Exception as save_exc:
            print(f"다운로드 실행 요약 저장 실패: {type(save_exc).__name__}: {save_exc}")


if __name__ == "__main__":
    sys.exit(main())
