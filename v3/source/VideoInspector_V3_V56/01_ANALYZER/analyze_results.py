import json
import re
import socket
import sys
from collections import Counter, defaultdict
from datetime import datetime
from html import escape
from pathlib import Path
import base64
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SHARED_PYTHON = PROJECT_ROOT / "04_SHARED" / "python"
if str(SHARED_PYTHON) not in sys.path:
    sys.path.insert(0, str(SHARED_PYTHON))
from manifest_analysis import parse_manifest
from command_log import CommandLog
from issue_tracker import build_issue_index
from urllib.parse import urlsplit, unquote, urljoin

MEDIA_EXT = {
    ".mp4", ".m4v", ".webm", ".mkv", ".mov", ".avi",
    ".ts", ".m4s", ".cmfv", ".cmfa", ".aac", ".m4a",
    ".mp3", ".wav", ".flac", ".ogg", ".ogv", ".mpd",
    ".m3u8", ".m3u", ".vid",
}
PLAYLIST_EXT = {".m3u8", ".m3u", ".mpd"}
SEGMENT_EXT = {".ts", ".m4s", ".cmfv", ".cmfa"}
DIRECT_FILE_EXT = {
    ".mp4", ".m4v", ".webm", ".mkv", ".mov", ".avi",
    ".aac", ".m4a", ".mp3", ".wav", ".flac", ".ogg", ".ogv", ".vid",
}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".bmp", ".ico"}
SUBTITLE_EXT = {".vtt", ".srt", ".ass", ".ssa", ".ttml", ".dfxp"}
FONT_EXT = {".woff", ".woff2", ".ttf", ".otf", ".eot"}
SCRIPT_EXT = {".js", ".mjs"}
PLAYLIST_HINTS = (".m3u8", ".m3u", ".mpd", "playlist", "manifest", "master.m3u")
AD_HINTS = (
    "doubleclick", "googlesyndication", "adservice", "popunder", "popup",
    "adsystem", "adnxs", "trafficjunky", "exoclick",
)
PLAYER_HINTS = (
    "dplayer", "hls", "video.js", "jwplayer", "plyr", "artplayer",
    "shaka", "clappr", "flowplayer", "mediaelement",
)


def load_events(session_dir):
    """Load the authoritative raw event files from root and URL-scoped folders.

    V18 stores page-scoped events under sites/<host>/<page-folder>/. Root files
    contain session/system events. Every raw event therefore exists in exactly
    one authoritative file; this loader recursively reads all event chunks.
    """
    session_dir = Path(session_dir)
    files = sorted(session_dir.rglob("events_*.jsonl"))
    events = []
    errors = []
    for fp in files:
        try:
            with fp.open("r", encoding="utf-8") as f:
                for lineno, line in enumerate(f, 1):
                    if not line.strip():
                        continue
                    try:
                        events.append(json.loads(line))
                    except Exception as exc:
                        errors.append({"file": str(fp.relative_to(session_dir)), "line": lineno, "error": str(exc)})
        except Exception as exc:
            errors.append({"file": str(fp.relative_to(session_dir)), "error": str(exc)})
    events.sort(key=lambda e: e.get("sequence", 0))
    return events, errors, files


def url_file_name(url):
    try:
        path = urlsplit(str(url or "")).path
        name = unquote(Path(path).name)
        return name or None
    except Exception:
        return None


def content_disposition_file_name(headers):
    if not isinstance(headers, dict):
        return None
    value = headers.get("content-disposition") or headers.get("Content-Disposition")
    if not value:
        return None
    m = re.search(r"filename\*?=(?:UTF-8''|\")?([^;\"]+)", str(value), re.I)
    return unquote(m.group(1).strip().strip('\"')) if m else None


def resource_file_name(url, headers=None):
    return content_disposition_file_name(headers) or url_file_name(url)


def format_file_size(size_bytes):
    try:
        n = int(size_bytes)
    except (TypeError, ValueError):
        return "UNKNOWN"
    if n < 0:
        return "UNKNOWN"
    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(n)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            if unit == "B":
                return f"{n:,} B"
            return f"{value:.2f} {unit} ({n:,} bytes)"
        value /= 1024
    return f"{n:,} bytes"


def url_host(url):
    try:
        return (urlsplit(url).hostname or "").lower()
    except Exception:
        return ""


def _path_and_ext(url):
    try:
        path = urlsplit(url).path.lower()
    except Exception:
        path = str(url or "").lower().split("?", 1)[0]
    return path, Path(path).suffix.lower()


def is_player_placeholder(url):
    """Recognize known neutral player assets without treating them as video content."""
    try:
        parsed = urlsplit(str(url or ""))
        host = (parsed.hostname or "").lower()
        path = (parsed.path or "").lower()
        return host.endswith("plyr.io") and path.rstrip("/") == "/static/blank.mp4"
    except Exception:
        return False


def classify_network(data):
    """Classify observed resources without discarding any raw network event.

    Explicit non-media MIME/extensions take precedence over generic browser
    media/range hints. This prevents fonts, subtitles, images and stylesheets
    from being promoted to video candidates merely because they were large or
    requested by a media-related page.
    """
    url = str(data.get("url") or data.get("request_url") or "")
    low = url.lower()
    ct = str(data.get("content_type") or "").lower().split(";", 1)[0].strip()
    path, ext = _path_and_ext(url)
    resource = str(data.get("resource_type") or "").lower()
    signals = []

    if any(x in low for x in AD_HINTS):
        signals.append("ad-hint")
    if low.startswith("blob:"):
        signals.append("blob-url")
    if ct.startswith("video/"):
        signals.append("video-mime")
    elif ct.startswith("audio/"):
        signals.append("audio-mime")
    if "mpegurl" in ct or "dash" in ct:
        signals.append("manifest-mime")
    if ext in MEDIA_EXT:
        signals.append("media-extension")
    if ext in PLAYLIST_EXT or any(x in path for x in PLAYLIST_HINTS):
        signals.append("playlist-path")
    if ext in SEGMENT_EXT:
        signals.append("segment-extension")
    if resource == "media":
        signals.append("browser-media-resource")
    if data.get("content_range") or data.get("accept_ranges"):
        signals.append("range-response")
    try:
        if int(data.get("content_length") or 0) >= 262144:
            signals.append("large-response")
    except (TypeError, ValueError):
        pass
    hint = data.get("response_class_hint") or data.get("request_class_hint")
    if hint:
        signals.append(str(hint))

    # Keep known player blank assets as evidence, but never rank as the title video.
    if is_player_placeholder(url):
        category = "PLAYER_PLACEHOLDER"
        signals.append("known-player-placeholder")
    # Explicit auxiliary-resource types always win over weak media hints.
    elif ct.startswith("image/") or ext in IMAGE_EXT or resource == "image":
        category = "IMAGE"
    elif resource == "font" or ext in FONT_EXT or ct.startswith("font/") or ct in {
        "application/font-woff", "application/font-woff2", "application/x-font-ttf",
        "application/x-font-opentype", "application/vnd.ms-fontobject",
    }:
        category = "FONT"
    elif resource == "stylesheet" or ct.startswith("text/css") or ext == ".css":
        category = "STYLE"
    elif resource == "script" or ct in {"application/javascript", "text/javascript", "application/x-javascript"} or ext in SCRIPT_EXT:
        category = "SCRIPT"
    elif ext in SUBTITLE_EXT or ct in {
        "text/vtt", "application/x-subrip", "application/ttml+xml",
        "text/srt", "text/x-ssa", "application/vnd.apple.mpegurl.subtitle",
    }:
        category = "SUBTITLE"
    elif ct.startswith("text/") and not ct.startswith(("text/vtt", "text/srt")):
        category = "TEXT_RESOURCE"
    elif ct in {"application/json", "text/json"} or "json" in ct or ext == ".json":
        category = "API_OR_JSON"
    elif "manifest-mime" in signals or ext in PLAYLIST_EXT:
        category = "MEDIA_MANIFEST"
    elif "segment-extension" in signals:
        category = "MEDIA_SEGMENT"
    elif "video-mime" in signals or "audio-mime" in signals:
        category = "MEDIA_DATA"
    elif ext in DIRECT_FILE_EXT:
        category = "MEDIA_FILE"
    elif resource == "media" or ("range-response" in signals and "large-response" in signals):
        category = "MEDIA_DATA"
    elif any(x in low for x in AD_HINTS):
        category = "ADVERTISEMENT_CANDIDATE"
    else:
        category = "UNKNOWN"

    return category, signals, ext, ct


def confidence_label(score):
    if score >= 0.85:
        return "CONFIRMED"
    if score >= 0.60:
        return "PROBABLE"
    if score >= 0.35:
        return "INFERRED"
    return "UNKNOWN"


def _downloadability(category, signals, status, content_type, resource_type, content_length):
    """Return conservative download evidence.

    This does not download anything. It states whether the observed request
    has enough evidence to be a useful direct/manifest candidate.
    """
    ct = (content_type or "").lower().split(";", 1)[0].strip()
    status_ok = False
    try:
        status_ok = 200 <= int(status) < 400
    except (TypeError, ValueError):
        pass

    if category == "MEDIA_FILE":
        score = 0.45
        method = "direct_file_candidate"
    elif category == "MEDIA_DATA":
        score = 0.40
        method = "direct_media_candidate"
    elif category == "MEDIA_SEGMENT":
        score = 0.35
        method = "segment_candidate"
    elif category == "MEDIA_MANIFEST":
        score = 0.50
        method = "hls_or_dash_manifest"
    else:
        return {
            "candidate": False,
            "method": "not_media",
            "score": 0.0,
            "status": "NOT_CANDIDATE",
            "reasons": [],
        }

    reasons = [category]
    if status_ok:
        score += 0.15
        reasons.append("successful_http_status")
    if ct.startswith("video/") or ct.startswith("audio/"):
        score += 0.20
        reasons.append("media_mime")
    if "browser-media-resource" in signals:
        score += 0.15
        reasons.append("browser_media_resource")
    if "range-response" in signals:
        score += 0.10
        reasons.append("range_support_or_range_response")
    if "large-response" in signals:
        score += 0.10
        reasons.append("large_response")
    if content_length:
        try:
            if int(content_length) > 0:
                score += 0.05
                reasons.append("content_length")
        except (TypeError, ValueError):
            pass

    score = min(score, 1.0)
    if category == "MEDIA_MANIFEST":
        status = "MANIFEST_CANDIDATE" if status_ok else "MANIFEST_OBSERVED"
    elif score >= 0.80:
        status = "STRONG_DIRECT_CANDIDATE"
    elif score >= 0.60:
        status = "DIRECT_CANDIDATE"
    else:
        status = "WEAK_CANDIDATE"

    return {
        "candidate": True,
        "method": method,
        "score": round(score, 3),
        "confidence": confidence_label(score),
        "status": status,
        "reasons": reasons,
    }


def _resolve_host_ips(host):
    if not host or host in {"localhost", "127.0.0.1", "::1"}:
        return []
    try:
        infos = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except Exception:
        return []
    out = []
    for item in infos:
        ip = item[4][0]
        if ip not in out:
            out.append(ip)
    return out[:20]


def server_network_evidence(url):
    """Local DNS evidence only; country/ASN are deliberately not guessed."""
    host = url_host(url)
    ips = _resolve_host_ips(host)
    return {
        "hostname": host or None,
        "resolved_ips": ips,
        "geo_country": None,
        "geo_country_confidence": "UNKNOWN",
        "asn": None,
        "network": None,
        "origin_country": None,
        "note": (
            "IP/ASN/country are not inferred from hostname alone. "
            "A resolved IP may belong to a CDN, proxy, Anycast edge, or "
            "reverse proxy rather than the origin server."
        ),
    }


def analyze(session_dir):
    session_dir = Path(session_dir)
    analysis_dir = session_dir / "analysis"
    analysis_dir.mkdir(exist_ok=True)

    events, parse_errors, files = load_events(session_dir)
    issue_index = build_issue_index(session_dir, events, files)
    by_type = Counter(e.get("event_type") for e in events)

    sequences = [e.get("sequence") for e in events if isinstance(e.get("sequence"), int)]
    sequence_gaps = []
    if sequences:
        for a, b in zip(sequences, sequences[1:]):
            if b != a + 1:
                sequence_gaps.append([a, b])

    sites = defaultdict(
        lambda: {
            "events": 0,
            "pages": set(),
            "frames": set(),
            "requests": 0,
            "responses": 0,
            "players": set(),
            "media": set(),
        }
    )
    pages = {}
    frames = {}
    players = {}
    requests = {}
    responses = {}
    popups = []
    nav = []
    timeline = []
    media_requests = []
    resource_inventory = []
    blob_refs = []
    failures = []
    player_events = []
    manifest_events = []

    for e in events:
        d = e.get("data") or {}
        typ = e.get("event_type")
        ts = e.get("timestamp")

        timeline.append(
            {
                "sequence": e.get("sequence"),
                "timestamp": ts,
                "event_type": typ,
                "severity": e.get("severity"),
                "url": d.get("url") or d.get("page_url") or d.get("frame_url"),
                "request_id": d.get("request_id"),
                "page_id": d.get("page_id"),
                "frame_id": d.get("frame_id"),
            }
        )

        # Site attribution must come from the page/frame context, never the
        # CDN host serving a network resource. Browser-internal pages are
        # tracked separately and excluded from external-site counts.
        context_url = (
            d.get("page_url") or d.get("page_url_at_event")
            or d.get("frame_url") or d.get("frame_url_at_event")
        )
        if not context_url and typ in {
            "PAGE_CREATED", "PAGE_OPENED_FROM_PAGE", "PAGE_NAVIGATED",
            "PAGE_NAVIGATION", "FRAME_NAVIGATED", "NAVIGATION",
        }:
            context_url = d.get("url")
        host = url_host(context_url) if str(context_url or "").lower().startswith(("http://", "https://")) else ""
        if host:
            sites[host]["events"] += 1

        pid = d.get("page_id")
        fid = d.get("frame_id")
        rid = d.get("request_id")
        plid = d.get("player_id")

        if host and pid:
            sites[host]["pages"].add(pid)
        if host and fid:
            sites[host]["frames"].add(fid)
        if pid:
            pages[pid] = {
                "page_id": pid,
                "page_url": d.get("page_url") or d.get("url"),
                "title": d.get("title"),
                "opener_page_id": d.get("opener_page_id"),
            }
        if fid:
            frames[fid] = {
                "frame_id": fid,
                "frame_url": d.get("frame_url"),
                "page_id": pid,
                "parent_frame_id": d.get("parent_frame_id"),
                "is_main_frame": d.get("is_main_frame"),
            }

        if rid and typ == "NETWORK_REQUEST":
            requests[rid] = e
        if rid and typ == "NETWORK_RESPONSE":
            responses[rid] = e
        if typ == "NETWORK_REQUEST":
            if host:
                sites[host]["requests"] += 1
        if typ == "NETWORK_RESPONSE":
            if host:
                sites[host]["responses"] += 1
        if typ == "NETWORK_REQUEST_FAILED":
            failures.append(e)

        if typ == "NETWORK_RESPONSE" and d.get("manifest_body_base64"):
            manifest_events.append(e)

        if typ in ("PLAYER_OBSERVATION", "PLAYER_STATE", "PLAYER_PLAYING", "PLAYER_SEEKING", "PLAYER_ENDED"):
            player_events.append(e)
            if plid:
                players[plid] = d
                if host:
                    sites[host]["players"].add(plid)

        if typ == "PAGE_CREATED" and d.get("opener_page_id"):
            popups.append(
                {
                    "type": "new_page",
                    "child_page_id": pid,
                    "child_url": d.get("page_url"),
                    "opener_page_id": d.get("opener_page_id"),
                    "opener_url": d.get("opener_url"),
                    "confidence": "CONFIRMED",
                }
            )
        if typ == "PAGE_OPENED_FROM_PAGE":
            popups.append(dict(d, confidence="CONFIRMED"))
        if typ == "FRAME_NAVIGATED":
            nav.append({"type": "frame_navigation", **d, "confidence": "CONFIRMED"})
        if typ == "PAGE_CLOSED":
            nav.append({"type": "page_closed", **d})

    # Match request/response metadata before classifying. This is critical for
    # extensionless media and for rejecting misleading URL names.
    for rid, req_event in requests.items():
        rd = req_event.get("data") or {}
        resp_event = responses.get(rid)
        resp_data = (resp_event or {}).get("data") or {}
        merged = dict(rd)
        for key in (
            "content_type",
            "content_length",
            "content_range",
            "accept_ranges",
            "response_class_hint",
            "status",
        ):
            if resp_data.get(key) is not None:
                merged[key] = resp_data.get(key)

        cat, signals, ext, ct = classify_network(merged)
        page_info = pages.get(rd.get("page_id"), {})
        # Event-time context is authoritative for historical network resources.
        # The page_id state can change later because a tab navigates, so falling
        # back to pages[page_id] for an existing event would re-label old
        # resources with the later site's URL/title.
        event_page_url = (
            rd.get("page_url_at_event")
            or rd.get("page_url")
            or None
        )
        event_page_title = (
            rd.get("page_title_at_event")
            or rd.get("page_title")
            or rd.get("title")
            or None
        )
        event_page_site = (
            rd.get("page_site_at_event")
            or (url_host(event_page_url) if event_page_url else None)
        )
        event_frame_url = rd.get("frame_url_at_event") or rd.get("frame_url")
        resource_inventory.append({
            "request_id": rid,
            "url": rd.get("url"),
            "file_name": resource_file_name(rd.get("url"), resp_data.get("headers")),
            "file_size_bytes": resp_data.get("content_length"),
            "file_size_display": format_file_size(resp_data.get("content_length")),
            "page_title": event_page_title,
            "page_title_at_event": event_page_title,
            "page_url_at_event": event_page_url,
            "page_site_at_event": event_page_site,
            "frame_url_at_event": event_frame_url,
            "page_id": rd.get("page_id"),
            "frame_id": rd.get("frame_id"),
            "page_site": event_page_site,
            "source_host": url_host(rd.get("url") or ""),
            "resource_type": rd.get("resource_type"),
            "category": cat,
            "content_type": ct,
            "content_length": resp_data.get("content_length"),
            "status": resp_data.get("status"),
            "signals": signals,
            "is_media_candidate": (cat.startswith("MEDIA") or "blob-url" in signals) and cat != "PLAYER_PLACEHOLDER",
        })

        if cat.startswith("MEDIA") or cat == "PLAYER_PLACEHOLDER" or "blob-url" in signals:
            item = {
                "request_id": rid,
                "url": rd.get("url"),
                "method": rd.get("method"),
                "resource_type": rd.get("resource_type"),
                "page_id": rd.get("page_id"),
                "frame_id": rd.get("frame_id"),
                "page_url_at_event": event_page_url,
                "page_title_at_event": event_page_title,
                "page_site_at_event": event_page_site,
                "frame_url_at_event": event_frame_url,
                "page_title": rd.get("page_title") or rd.get("title") or page_info.get("title"),
                "resource_file_name": resource_file_name(rd.get("url"), resp_data.get("headers")),
                "file_size_bytes": resp_data.get("content_length"),
                "file_size_display": format_file_size(resp_data.get("content_length")),
                "timestamp": req_event.get("timestamp"),
                "category": cat,
                "signals": signals,
                "extension": ext,
                "content_type": ct,
                "status": resp_data.get("status"),
                "request_headers": rd.get("headers"),
                "request_context": rd.get("request_context"),
            }
            # Conservative initial score. A successful response and strong
            # evidence are applied below.
            item["confidence"] = confidence_label(
                0.55 if cat in {"MEDIA_MANIFEST", "MEDIA_DATA"} else 0.45
            )
            item["downloadability"] = _downloadability(
                cat,
                signals,
                resp_data.get("status"),
                ct,
                rd.get("resource_type"),
                resp_data.get("content_length"),
            )
            item["server_network"] = server_network_evidence(rd.get("url") or "")
            media_requests.append(item)
            if "blob-url" in signals:
                blob_refs.append(item)

    # Preserve media-like responses even when no matching request id exists.
    known_response_ids = {rid for rid in requests.keys() if rid is not None}
    for response_index, resp_event in enumerate(events):
        if resp_event.get("event_type") != "NETWORK_RESPONSE":
            continue
        resp_data = resp_event.get("data") or {}
        rid = resp_data.get("request_id")
        if rid and rid in known_response_ids:
            continue
        response_url = resp_data.get("request_url") or resp_data.get("url")
        if not response_url:
            continue
        merged = dict(resp_data)
        merged["url"] = response_url
        cat, signals, ext, ct = classify_network(merged)
        response_page_url = (
            resp_data.get("page_url_at_event")
            or resp_data.get("page_url")
            or None
        )
        response_page_title = (
            resp_data.get("page_title_at_event")
            or resp_data.get("page_title")
            or resp_data.get("title")
            or None
        )
        response_page_site = (
            resp_data.get("page_site_at_event")
            or (url_host(response_page_url) if response_page_url else None)
        )
        response_frame_url = resp_data.get("frame_url_at_event") or resp_data.get("frame_url")
        resource_inventory.append({
            "request_id": rid or f"response-only-{resp_event.get('sequence', response_index)}",
            "url": response_url,
            "file_name": resource_file_name(response_url, resp_data.get("headers")),
            "file_size_bytes": resp_data.get("content_length"),
            "file_size_display": format_file_size(resp_data.get("content_length")),
            "page_title": response_page_title,
            "page_title_at_event": response_page_title,
            "page_url_at_event": response_page_url,
            "page_site_at_event": response_page_site,
            "frame_url_at_event": response_frame_url,
            "page_id": resp_data.get("page_id"),
            "frame_id": resp_data.get("frame_id"),
            "page_site": response_page_site,
            "source_host": url_host(response_url),
            "resource_type": resp_data.get("resource_type"),
            "category": cat,
            "content_type": ct,
            "content_length": resp_data.get("content_length"),
            "status": resp_data.get("status"),
            "signals": signals,
            "is_media_candidate": (cat.startswith("MEDIA") or "blob-url" in signals) and cat != "PLAYER_PLACEHOLDER",
            "correlation_status": "RESPONSE_WITHOUT_REQUEST_ID",
        })
        if not (cat.startswith("MEDIA") or cat == "PLAYER_PLACEHOLDER" or "blob-url" in signals):
            continue
        synthetic_id = rid or f"response-only-{resp_event.get('sequence', response_index)}"
        media_requests.append({
            "request_id": synthetic_id,
            "url": response_url,
            "method": resp_data.get("method"),
            "resource_type": resp_data.get("resource_type"),
            "page_id": resp_data.get("page_id"),
            "frame_id": resp_data.get("frame_id"),
            "page_url_at_event": response_page_url,
            "page_title_at_event": response_page_title,
            "page_site_at_event": response_page_site,
            "frame_url_at_event": response_frame_url,
            "page_title": resp_data.get("page_title") or resp_data.get("title"),
            "resource_file_name": resource_file_name(response_url, resp_data.get("headers")),
            "file_size_bytes": resp_data.get("content_length"),
            "file_size_display": format_file_size(resp_data.get("content_length")),
            "timestamp": resp_event.get("timestamp"),
            "category": cat,
            "signals": signals + ["response-without-correlated-request"],
            "extension": ext,
            "content_type": ct,
            "status": resp_data.get("status"),
            "response": {
                "status": resp_data.get("status"),
                "content_type": resp_data.get("content_type"),
                "content_length": resp_data.get("content_length"),
                "content_range": resp_data.get("content_range"),
                "headers": resp_data.get("headers"),
                "content_encoding": resp_data.get("content_encoding"),
            },
            "confidence": confidence_label(0.45),
            "downloadability": _downloadability(
                cat, signals, resp_data.get("status"), ct,
                resp_data.get("resource_type"), resp_data.get("content_length")
            ),
            "server_network": server_network_evidence(response_url),
            "correlation_status": "RESPONSE_WITHOUT_REQUEST_ID",
            "player_relation": {
                "player_id": None,
                "confidence": "UNKNOWN",
                "basis": ["request event could not be correlated"],
            },
        })

    # Build the latest known native-player state so each media request can be
    # enriched with its originating page/site and playback duration.
    player_state_by_id = {}
    for pe in player_events:
        pd = pe.get("data") or {}
        player_id = pd.get("player_id")
        if player_id:
            old = player_state_by_id.get(player_id, {})
            merged = dict(old)
            merged.update({k: v for k, v in pd.items() if v is not None})
            player_state_by_id[player_id] = merged

    # Add response evidence and player proximity.
    for item in media_requests:
        rid = item["request_id"]
        resp = responses.get(rid)
        req = requests.get(rid)

        if resp:
            rd = resp.get("data") or {}
            item["response"] = {
                "status": rd.get("status"),
                "content_type": rd.get("content_type"),
                "content_length": rd.get("content_length"),
                "content_range": rd.get("content_range"),
                "headers": rd.get("headers"),
                "content_encoding": rd.get("content_encoding"),
            }

            status = rd.get("status")
            try:
                status_ok = 200 <= int(status) < 400
            except (TypeError, ValueError):
                status_ok = False

            if status_ok:
                score = 0.60
                if item["category"] == "MEDIA_MANIFEST":
                    score += 0.10
                if str(rd.get("content_type") or "").lower().startswith(("video/", "audio/")):
                    score += 0.20
                if item["resource_type"] == "media":
                    score += 0.10
                if rd.get("content_range") or rd.get("accept_ranges"):
                    score += 0.05
                item["confidence"] = confidence_label(min(score, 1.0))

                item["downloadability"] = _downloadability(
                    item["category"],
                    item["signals"],
                    status,
                    rd.get("content_type") or item["content_type"],
                    item["resource_type"],
                    rd.get("content_length"),
                )

        if req:
            item["redirected_from_request_id"] = (
                req.get("data") or {}
            ).get("redirected_from_request_id")

        best = None
        best_score = 0.0
        best_delta = None
        if item.get("timestamp"):
            try:
                t0 = datetime.fromisoformat(
                    item["timestamp"].replace("Z", "+00:00")
                ).timestamp()
            except Exception:
                t0 = None
        else:
            t0 = None

        for pe in player_events:
            pd = pe.get("data") or {}
            if item.get("frame_id") and pd.get("frame_id") != item.get("frame_id"):
                continue

            score = 0.0
            if item.get("page_id") and pd.get("page_id") == item.get("page_id"):
                score += 0.35
            if item.get("frame_id") and pd.get("frame_id") == item.get("frame_id"):
                score += 0.35

            if t0:
                try:
                    tp = datetime.fromisoformat(
                        (pe.get("timestamp") or "").replace("Z", "+00:00")
                    ).timestamp()
                    dt = abs(t0 - tp)
                    if dt <= 2:
                        score += 0.30
                        delta_for_player = dt
                    elif dt <= 10:
                        score += 0.15
                        delta_for_player = dt
                    else:
                        delta_for_player = None
                except Exception:
                    delta_for_player = None
            else:
                delta_for_player = None

            if score > best_score and pd.get("player_id"):
                best_score = score
                best = pd
                best_delta = delta_for_player

        if best and best_score >= 0.60:
            relation_basis = []
            if item.get("page_id") and item.get("page_id") == best.get("page_id"):
                relation_basis.append("page_id_match")
            if item.get("frame_id") and item.get("frame_id") == best.get("frame_id"):
                relation_basis.append("frame_id_match")
            if best_delta is not None:
                relation_basis.append("temporal_proximity")
            item["player_relation"] = {
                "player_id": best.get("player_id"),
                "confidence": confidence_label(best_score),
                "score": round(best_score, 3),
                "basis": relation_basis,
            }
            item["player_relation"]["basis"] = [
                x for x in item["player_relation"]["basis"] if x
            ]
        elif item.get("category", "").startswith("MEDIA") or item.get("category") == "PLAYER_PLACEHOLDER":
            item["player_relation"] = {
                "player_id": None,
                "confidence": "UNKNOWN",
                "basis": ["no sufficiently strong player observation"],
            }

        # Keep the page/site that initiated the media request separate from
        # the CDN/media host that actually served the bytes. Use the request/response
        # event's own page context; do not look up the page's later state.
        page_info = pages.get(item.get("page_id"), {})
        page_url = item.get("page_url_at_event") or page_info.get("page_url")
        page_title = item.get("page_title_at_event") or item.get("page_title") or page_info.get("title")
        page_site = item.get("page_site_at_event") or (url_host(page_url) if page_url else None)
        item["site_relation"] = {
            "page_url": page_url,
            "page_title": page_title,
            "page_site": page_site,
            "media_source_host": url_host(item.get("url") or ""),
            "page_id": item.get("page_id"),
            "frame_id": item.get("frame_id"),
            "frame_url": item.get("frame_url_at_event"),
            "event_timestamp": item.get("timestamp"),
            "relation_note": "page_url/page_title/page_site are taken from the network event context at event time when available; media_source_host is the host serving this candidate. Later navigation state is not used to rewrite historical events.",
        }
        item["resource_file_name"] = item.get("resource_file_name") or resource_file_name(item.get("url"), (item.get("response") or {}).get("headers"))

        relation = item.get("player_relation") or {}
        linked_player = player_state_by_id.get(relation.get("player_id"), {})
        duration = linked_player.get("duration")
        duration_valid = isinstance(duration, (int, float)) and 0 < duration < 10**7
        media_role = str(linked_player.get("media_role") or "").upper()
        item["playback"] = {
            "player_id": relation.get("player_id"),
            "player_context_duration_seconds": duration if duration_valid else None,
            "player_context_duration_display": (
                f"{int(duration)//60}:{int(duration)%60:02d}" if duration_valid else None
            ),
            "duration_meaning": "duration of the linked player element; NOT the duration of this individual network file/segment",
            "duration_source": "native_media_element" if duration_valid else None,
            "duration_note": "player duration may be unavailable for segmented, live, DRM, or non-native players",
        }

        response_info = item.get("response") or {}
        try:
            size_bytes = int(response_info.get("content_length")) if response_info.get("content_length") is not None else None
        except (TypeError, ValueError):
            size_bytes = None
        is_media_payload = item.get("category") in {"MEDIA_FILE", "MEDIA_DATA"} and (
            str(item.get("content_type") or "").lower().startswith(("video/", "audio/"))
            or "browser-media-resource" in item.get("signals", [])
            or item.get("category") == "MEDIA_FILE"
        )
        # Do not flag ordinary HLS/DASH segments, manifests, subtitles, images,
        # or preview players as ads based only on their small byte size/duration.
        small_file = is_media_payload and size_bytes is not None and 0 < size_bytes < 2_000_000
        linked_confidently = relation.get("confidence") in {"CONFIRMED", "PROBABLE"}
        short_duration = (
            is_media_payload and linked_confidently and duration_valid
            and duration < 60 and media_role != "PREVIEW"
        )
        review_reasons = []
        if small_file:
            review_reasons.append("MEDIA_PAYLOAD_UNDER_2MB_REVIEW")
        if short_duration:
            review_reasons.append("LINKED_PLAYER_UNDER_60_SECONDS_REVIEW")
        item["ad_review"] = {
            "status": "REVIEW_AS_POSSIBLE_AD" if review_reasons else "NOT_FLAGGED_BY_MEDIA_SIZE_OR_PLAYER_DURATION",
            "possible_ad": bool(review_reasons),
            "reasons": review_reasons,
            "file_size_bytes": size_bytes,
            "small_file_threshold_bytes": 2_000_000,
            "player_context_duration_seconds": duration if duration_valid else None,
            "short_duration_threshold_seconds": 60,
            "applied_only_to_media_payload": True,
            "warning": "Heuristic only: short legitimate videos and small media payloads/segments can be real content. No observed resource is discarded.",
        }

    # V23: connect known player placeholder requests to real media observed
    # in the same player/frame/page. This is a trace, not proof of title identity.
    placeholder_items = [x for x in media_requests if x.get("category") == "PLAYER_PLACEHOLDER"]
    player_source_trace = []
    for placeholder in placeholder_items:
        rel = placeholder.get("player_relation") or {}
        pid = rel.get("player_id")
        related = []
        for candidate in media_requests:
            if candidate is placeholder or candidate.get("category") == "PLAYER_PLACEHOLDER":
                continue
            same_player = bool(pid and (candidate.get("player_relation") or {}).get("player_id") == pid)
            same_frame = bool(placeholder.get("frame_id") and candidate.get("frame_id") == placeholder.get("frame_id"))
            same_page = bool(placeholder.get("page_id") and candidate.get("page_id") == placeholder.get("page_id"))
            if same_player or (same_frame and same_page):
                related.append({
                    "request_id": candidate.get("request_id"), "url": candidate.get("url"),
                    "category": candidate.get("category"), "content_type": candidate.get("content_type"),
                    "http_status": (candidate.get("response") or {}).get("status", candidate.get("status")),
                    "player_id": (candidate.get("player_relation") or {}).get("player_id"),
                    "player_relation_confidence": (candidate.get("player_relation") or {}).get("confidence"),
                    "timestamp": candidate.get("timestamp"),
                    "file_size_bytes": candidate.get("file_size_bytes"),
                })
        related.sort(key=lambda x: x.get("timestamp") or "")
        player_source_trace.append({
            "placeholder_request_id": placeholder.get("request_id"),
            "placeholder_url": placeholder.get("url"),
            "placeholder_role": "KNOWN_PLAYER_INITIALIZATION_OR_EMPTY_STATE_ASSET",
            "page_id": placeholder.get("page_id"), "frame_id": placeholder.get("frame_id"),
            "page_url": placeholder.get("page_url_at_event"),
            "player_relation": rel, "related_media_requests": related,
            "interpretation": "같은 플레이어/프레임/페이지의 실제 미디어 후보를 시간순으로 연결한 조사 단서. 재생 상태와 매니페스트 구조를 추가 검증해야 함.",
        })
    primary_video_candidates = [
        x for x in media_requests
        if x.get("category") in {"MEDIA_FILE", "MEDIA_DATA", "MEDIA_MANIFEST", "MEDIA_SEGMENT"}
        and (x.get("player_relation") or {}).get("confidence") in {"CONFIRMED", "PROBABLE"}
        and bool((x.get("player_relation") or {}).get("player_id"))
    ]

    # Pattern analysis.
    url_counter = Counter()
    path_counter = Counter()
    mime_counter = Counter()
    domain_counter = Counter()
    status_counter = Counter()

    for e in events:
        d = e.get("data") or {}
        u = d.get("url") or d.get("request_url")
        if u:
            url_counter[u] += 1
            domain_counter[url_host(u)] += 1
            try:
                path_counter[urlsplit(u).path] += 1
            except Exception:
                pass
        if d.get("content_type"):
            mime_counter[str(d.get("content_type")).split(";", 1)[0]] += 1
        if d.get("status") is not None:
            status_counter[str(d.get("status"))] += 1

    repeated = [
        {"url": u, "count": c}
        for u, c in url_counter.most_common()
        if c > 1
    ][:200]

    sequential = []
    for u, c in url_counter.items():
        m = re.search(
            r"(?P<prefix>.*?)(?P<num>\d+)(?P<suffix>\.[^/?#]+)?$",
            urlsplit(u).path,
        )
        if m:
            sequential.append(
                {
                    "url": u,
                    "number": int(m.group("num")),
                    "prefix": m.group("prefix"),
                    "suffix": m.group("suffix"),
                    "count": c,
                }
            )
    sequential = sequential[:500]

    sites_out = {
        k: {
            **v,
            "pages": sorted(v["pages"]),
            "frames": sorted(v["frames"]),
            "players": sorted(v["players"]),
            "media": sorted(v["media"]),
        }
        for k, v in sites.items()
    }

    monitored_sites = {
        "COKCOK": ("cokcok",),
        "MVKING": ("mvking",),
        "MIMITV": ("mimitv", "mimi-tv"),
        "AV19": ("av19",),
        "TVMON": ("tvmon",),
    }
    observed_hosts = [str(x).lower() for x in sites_out]
    site_coverage = {}
    for site_name, aliases in monitored_sites.items():
        matches = sorted(h for h in observed_hosts if any(alias in h for alias in aliases))
        site_coverage[site_name] = {
            "status": "OBSERVED" if matches else "NOT_OBSERVED",
            "matched_hosts": matches,
            "note": "NOT_OBSERVED는 이번 세션의 원본 이벤트에서 사이트를 확인하지 못했다는 뜻이며, 사이트 접속 실패와 동일하지 않습니다."
        }

    summary = {
        "session_dir": str(session_dir),
        "monitored_site_coverage": site_coverage,
        "monitored_site_count": len(monitored_sites),
        "monitored_site_observed_count": sum(1 for x in site_coverage.values() if x["status"] == "OBSERVED"),
        "event_count": len(events),
        "event_type_counts": dict(by_type),
        "chunk_files": [f.name for f in files],
        "parse_errors": parse_errors,
        "sequence_gaps": sequence_gaps,
        "sites": sorted(sites_out),
        "external_site_count": len(sites_out),
        "pages": len(pages),
        "tab_count": len(pages),
        "unique_page_url_count": len({
            str(v.get("page_url")) for v in pages.values()
            if str(v.get("page_url") or "").lower().startswith(("http://", "https://"))
        }),
        "internal_browser_page_count": sum(
            1 for v in pages.values()
            if v.get("page_url") and not str(v.get("page_url")).lower().startswith(("http://", "https://"))
        ),
        "frames": len(frames),
        "players": len(players),
        "media_request_candidates": len(media_requests),
        "resource_inventory_count": len(resource_inventory),
        "captured_manifest_count": len(manifest_events),
        "resource_inventory_category_counts": dict(Counter(x["category"] for x in resource_inventory)),
        "response_only_media_candidates": sum(1 for x in media_requests if x.get("correlation_status") == "RESPONSE_WITHOUT_REQUEST_ID"),
        "failed_requests": len(failures),  # backward-compatible: failed event count
        "failed_request_events": len(failures),
        "failed_request_unique_ids": len({(e.get("data") or {}).get("request_id") for e in failures
                                           if (e.get("data") or {}).get("request_id")}),
        "failed_request_events_without_id": sum(1 for e in failures
                                                  if not (e.get("data") or {}).get("request_id")),
        "page_visibility_events": by_type.get("PAGE_VISIBILITY_CHANGED", 0)
        + by_type.get("PAGE_VISIBILITY_OBSERVED", 0),
        "page_focus_events": by_type.get("PAGE_FOCUS_CHANGED", 0)
        + by_type.get("PAGE_FOCUS_OBSERVED", 0),
    }

    resource_analysis = {
        "count": len(resource_inventory),
        "category_counts": dict(Counter(x["category"] for x in resource_inventory)),
        "items": resource_inventory,
        "note": "Inventory is an analysis index of observed request/response resources. Raw JSONL events remain the complete source of truth; no resources are discarded.",
    }

    media_analysis = {
        "count": len(media_requests),
        "items": media_requests,
        "blob_urls": blob_refs,
        "downloadability_note": (
            "Downloadability is an evidence score only. V3 does not download "
            "media in this build."
        ),
        "server_country_note": (
            "Country is intentionally UNKNOWN unless an external GeoIP "
            "database/provider is explicitly configured. DNS IP resolution "
            "alone does not prove origin-server country."
        ),
    }

    patterns = {
        "repeated_urls": repeated,
        "sequential_path_candidates": sequential,
        "mime_counts": dict(mime_counter),
        "domain_counts": dict(domain_counter),
        "status_counts": dict(status_counter),
        "path_counts": dict(path_counter.most_common(500)),
    }

    player_family_counts = Counter()
    media_role_counts = Counter()
    for pe in player_events:
        pd = pe.get("data") or {}
        for family in (
            pd.get("detected_players")
            or pd.get("detected_player_globals")
            or []
        ):
            player_family_counts[str(family)] += 1
        role = pd.get("media_role")
        if role:
            media_role_counts[str(role)] += 1

    player_analysis = {
        "player_count": len(players),
        "players": players,
        "player_event_count": len(player_events),
        "player_family_event_counts": dict(player_family_counts),
        "media_role_event_counts": dict(media_role_counts),
    }

    relationships = {
        "page_opener": popups,
        "frame_navigation": nav,
        "request_player_relations": [
            x for x in media_requests if "player_relation" in x
        ],
        "redirects": [
            {
                "request_id": rid,
                "from": (e.get("data") or {}).get("redirected_from_request_id"),
                "url": (e.get("data") or {}).get("url"),
            }
            for rid, e in requests.items()
            if (e.get("data") or {}).get("redirected_from_request_id")
        ],
    }

    popup_analysis = {"count": len(popups), "items": popups}
    frame_analysis = {"count": len(frames), "frames": list(frames.values())}

    finished_ids = {
        (e.get("data") or {}).get("request_id")
        for e in events
        if e.get("event_type") == "NETWORK_REQUEST_FINISHED"
    }
    failed_ids = {
        (e.get("data") or {}).get("request_id")
        for e in events
        if e.get("event_type") == "NETWORK_REQUEST_FAILED"
    }

    request_states = {}
    for rid in requests:
        if rid in failed_ids:
            state = "FAILED"
        elif rid in finished_ids:
            state = "FINISHED"
        elif rid in responses:
            state = "RESPONSE_RECEIVED_NO_FINISH_EVENT"
        else:
            state = "NO_RESPONSE_OR_TERMINAL_EVENT"
        request_states[rid] = state

    critical_player_errors = by_type.get("PLAYER_FRAME_UNAVAILABLE", 0)
    transient_player_navigation_skips = by_type.get("PLAYER_FRAME_NAVIGATION_SKIPPED", 0)
    unresolved_request_ids = [
        rid for rid in requests
        if rid not in responses and rid not in failed_ids and rid not in finished_ids
    ]
    response_without_request_ids = [rid for rid in responses if rid not in requests]
    response_without_request_events = sum(
        1 for e in events
        if e.get("event_type") == "NETWORK_RESPONSE"
        and not (e.get("data") or {}).get("request_id")
    )
    audit_flags = []
    if parse_errors:
        audit_flags.append("RAW_EVENT_PARSE_ERRORS")
    if sequence_gaps:
        audit_flags.append("RAW_EVENT_SEQUENCE_GAPS")
    if critical_player_errors:
        audit_flags.append("PLAYER_FRAME_OBSERVATION_ERRORS")
    if unresolved_request_ids:
        audit_flags.append("REQUESTS_WITHOUT_TERMINAL_EVENT")
    if response_without_request_ids or response_without_request_events:
        audit_flags.append("RESPONSES_WITHOUT_CORRELATED_REQUEST")
    if transient_player_navigation_skips:
        audit_flags.append("TRANSIENT_PLAYER_NAVIGATION_SKIPS")

    # GOOD means basic event-stream integrity only, not complete observability.
    if parse_errors or sequence_gaps or critical_player_errors or unresolved_request_ids or response_without_request_ids or response_without_request_events:
        collection_quality = "REVIEW"
    else:
        collection_quality = "GOOD"

    audit = {
        "raw_events_preserved": True,
        "event_count": len(events),
        "sequence_gaps": sequence_gaps,
        "parse_errors": parse_errors,
        "requests": len(requests),
        "responses": len(responses),
        "request_without_response": [
            rid for rid in requests if rid not in responses
        ],
        "response_without_request": [
            rid for rid in responses if rid not in requests
        ],
        "finished_requests": len(finished_ids),
        "failed_requests": len(failed_ids),
        "request_state_counts": dict(Counter(request_states.values())),
        "request_states": request_states,
        "player_frame_unavailable_events": critical_player_errors,
        "player_frame_navigation_skipped_events": transient_player_navigation_skips,
        "lossless_guard_note": "PatternGuard does not suppress repeated raw events.",
        "collection_quality": collection_quality,
        "audit_flags": audit_flags,
        "unresolved_request_ids": unresolved_request_ids,
        "response_without_request_ids": response_without_request_ids,
        "response_without_request_events_missing_id": response_without_request_events,
        "transient_navigation_skips_are_nonfatal": True,
        "quality_scope_note": "GOOD indicates basic event-stream integrity only; it does not prove every media source, worker, shadow root, DRM path, or streaming segment was observable.",
    }

    # Correlate manifest-declared child playlists/segments with resources actually
    # observed by the browser. This is metadata evidence only: response bodies for
    # media segments are deliberately not captured, so no byte-signature claim is made.
    observed_by_url = defaultdict(list)
    for rid, req_event in requests.items():
        rd = req_event.get("data") or {}
        url = rd.get("url")
        if url:
            observed_by_url[url].append((rid, req_event, responses.get(rid)))
    for response_index, response_event in enumerate(events):
        if response_event.get("event_type") != "NETWORK_RESPONSE":
            continue
        response_data = response_event.get("data") or {}
        response_rid = response_data.get("request_id")
        if response_rid and response_rid in requests:
            continue
        for response_url in {response_data.get("url"), response_data.get("request_url")} - {None, ""}:
            observed_by_url[response_url].append((response_rid or f"response-only-{response_event.get('sequence', response_index)}", None, response_event))

    def validate_declared_resource(url):
        matches = observed_by_url.get(url, [])
        if not matches:
            return {"url": url, "observation_status": "NOT_OBSERVED",
                    "validation_status": "UNVERIFIED", "evidence": []}
        # Prefer a completed response; retain all matching request IDs for audit.
        matches = sorted(matches, key=lambda x: (x[2] is not None, x[0] or ""), reverse=True)
        rid, req_event, resp_event = matches[0]
        rd = (req_event or {}).get("data") or {}
        resp = (resp_event or {}).get("data") or {}
        status = resp.get("status")
        mime = str(resp.get("content_type") or "").split(";", 1)[0].strip().lower()
        try:
            size = int(resp.get("content_length")) if resp.get("content_length") is not None else None
        except (TypeError, ValueError):
            size = None
        evidence = []
        if status is not None:
            evidence.append("http_status")
        if mime:
            evidence.append("content_type")
        if size is not None:
            evidence.append("content_length")
        if resp.get("content_range"):
            evidence.append("content_range")
        media_mime = mime.startswith(("video/", "audio/")) or mime in {
            "application/mp2t", "application/vnd.apple.mpegurl-segment", "application/octet-stream"
        }
        image_or_text = mime.startswith(("image/", "text/")) or mime in {
            "text/css", "application/javascript", "application/json", "application/xml", "image/svg+xml"
        }
        successful = isinstance(status, int) and 200 <= status < 300
        if successful and media_mime and mime != "application/octet-stream":
            validation = "MEDIA_MIME_SUPPORTED_NOT_BYTE_VERIFIED"
        elif successful and image_or_text:
            validation = "OBSERVED_NON_MEDIA_MIME"
        elif successful and mime == "application/octet-stream":
            validation = "OBSERVED_BINARY_TYPE_UNVERIFIED"
        elif resp_event is None:
            validation = "REQUEST_OBSERVED_RESPONSE_MISSING"
        else:
            validation = "OBSERVED_RESPONSE_NOT_MEDIA_VERIFIED"
        return {"url": url, "observation_status": ("REQUEST_AND_RESPONSE_OBSERVED" if req_event and resp_event else
                "RESPONSE_WITHOUT_CORRELATED_REQUEST" if resp_event else "REQUEST_OBSERVED"),
            "validation_status": validation, "request_id": rid, "status": status,
            "content_type": resp.get("content_type"), "content_length": size,
            "content_range": resp.get("content_range"), "resource_type": rd.get("resource_type") or resp.get("resource_type"),
            "page_id": rd.get("page_id"), "frame_id": rd.get("frame_id"),
            "evidence": evidence, "all_matching_request_ids": [x[0] for x in matches]}

    download_items = []
    stream_relationships = []
    validation_items = []
    for event in manifest_events:
        d = event.get("data") or {}
        try:
            raw = base64.b64decode(d.get("manifest_body_base64", ""), validate=True)
            text_body = raw.decode("utf-8-sig", errors="replace")
            parsed = parse_manifest(text_body, d.get("url") or d.get("request_url"), d.get("content_type"))
        except Exception as exc:
            parsed = {"status": "PARSE_ERROR", "error": f"{type(exc).__name__}: {exc}"}

        manifest_url = d.get("url") or d.get("request_url")
        declared = []
        unexpanded_dash_templates = []
        if parsed.get("format") == "HLS":
            declared.extend(x.get("url") for x in parsed.get("variants", []) if x.get("url"))
            declared.extend(x.get("uri") for x in parsed.get("renditions", []) if x.get("uri"))
            declared.extend(x.get("url") for x in parsed.get("segments", []) if x.get("url"))
            init = parsed.get("init_segment") or {}
            if init.get("url"):
                declared.append(init["url"])
        elif parsed.get("format") == "DASH":
            for track in parsed.get("tracks", []):
                if track.get("base_url"):
                    declared.append(track["base_url"])
                template = track.get("segment_template") or {}
                if template.get("media") or template.get("initialization"):
                    unexpanded_dash_templates.append({"track_id": track.get("id"), "base_url": track.get("base_url"),
                        "media_template": template.get("media"), "initialization_template": template.get("initialization"),
                        "timeline": template.get("timeline")})
                seglist = track.get("segment_list") or {}
                declared.extend(urljoin(track.get("base_url") or manifest_url, x.get("media"))
                                for x in seglist.get("segments", []) if x.get("media"))

        child_validation = [validate_declared_resource(url) for url in dict.fromkeys(declared)]
        # Segment sizing is reported separately from playlists/variants and init data.
        # Content-Length is the observed response size, not proof of a complete segment
        # when range responses or partial transfers are involved.
        segment_urls = []
        if parsed.get("format") == "HLS":
            segment_urls = [x.get("url") for x in parsed.get("segments", []) if x.get("url")]
        elif parsed.get("format") == "DASH":
            for track in parsed.get("tracks", []):
                seglist = track.get("segment_list") or {}
                segment_urls.extend(urljoin(track.get("base_url") or manifest_url, x.get("media"))
                                    for x in seglist.get("segments", []) if x.get("media"))
        segment_validation = [validate_declared_resource(url) for url in dict.fromkeys(segment_urls)]
        known_segment_sizes = [x.get("content_length") for x in segment_validation
                               if isinstance(x.get("content_length"), int) and x.get("content_length") >= 0]
        segment_size_sum = sum(known_segment_sizes)
        segment_size_coverage = (len(known_segment_sizes) / len(segment_validation)) if segment_validation else None
        observed_media = sum(x["validation_status"] == "MEDIA_MIME_SUPPORTED_NOT_BYTE_VERIFIED" for x in child_validation)
        observed_nonmedia = sum(x["validation_status"] == "OBSERVED_NON_MEDIA_MIME" for x in child_validation)
        observed_binary = sum(x["validation_status"] == "OBSERVED_BINARY_TYPE_UNVERIFIED" for x in child_validation)
        unobserved = sum(x["observation_status"] == "NOT_OBSERVED" for x in child_validation)

        # Link only when page/frame/time evidence is sufficient; never assign a
        # player merely because it is the only player on a site.
        best_player, best_score, best_delta = None, 0.0, None
        try:
            t0 = datetime.fromisoformat((event.get("timestamp") or "").replace("Z", "+00:00")).timestamp()
        except Exception:
            t0 = None
        for pe in player_events:
            pd = pe.get("data") or {}
            if d.get("frame_id") and pd.get("frame_id") and d.get("frame_id") != pd.get("frame_id"):
                continue
            score = 0.0
            if d.get("page_id") and pd.get("page_id") == d.get("page_id"):
                score += 0.35
            if d.get("frame_id") and pd.get("frame_id") == d.get("frame_id"):
                score += 0.35
            delta = None
            if t0:
                try:
                    tp = datetime.fromisoformat((pe.get("timestamp") or "").replace("Z", "+00:00")).timestamp()
                    delta = abs(t0 - tp)
                    if delta <= 2: score += 0.30
                    elif delta <= 10: score += 0.15
                except Exception:
                    delta = None
            if score > best_score and pd.get("player_id"):
                best_player, best_score, best_delta = pd, score, delta
        player_relation = {"player_id": best_player.get("player_id") if best_player and best_score >= 0.60 else None,
            "confidence": confidence_label(best_score) if best_player and best_score >= 0.60 else "UNKNOWN",
            "score": round(best_score, 3), "basis": [x for x in (
                "page_id_match" if best_player and d.get("page_id") == best_player.get("page_id") else None,
                "frame_id_match" if best_player and d.get("frame_id") == best_player.get("frame_id") else None,
                "temporal_proximity" if best_delta is not None and best_delta <= 10 else None) if x]}
        request_id = d.get("request_id")
        source_status = d.get("status")
        download_status = "MANIFEST_PARSED_NOT_DOWNLOAD_VERIFIED"
        if parsed.get("status") != "PARSED":
            download_status = "MANIFEST_PARSE_FAILED"
        elif parsed.get("format") == "HLS" and any(
                (k.get("method") or "").upper() == "AES-128" and
                (k.get("key_format") or "identity").lower() in ("identity", "")
                for k in parsed.get("keys", [])):
            download_status = "AES128_IDENTITY_KEY_DECLARED_ACCESS_NOT_VERIFIED"
        elif parsed.get("content_protection_indicated") or any(
                k.get("drm_or_encryption_indicated") for k in parsed.get("keys", [])):
            download_status = "PROTECTED_OR_UNSUPPORTED_ENCRYPTION_REVIEW_REQUIRED"
        elif child_validation and observed_media:
            download_status = "MEDIA_RESPONSES_OBSERVED_NOT_BYTE_VERIFIED"
        elif child_validation and observed_nonmedia and not observed_media:
            download_status = "DECLARED_RESOURCES_OBSERVED_AS_NON_MEDIA"
        elif child_validation and observed_binary:
            download_status = "BINARY_RESPONSES_OBSERVED_UNVERIFIED"
        elif unexpanded_dash_templates:
            download_status = "DASH_TEMPLATE_RECORDED_NOT_EXPANDED"
        elif child_validation and unobserved == len(child_validation):
            download_status = "DECLARED_RESOURCES_NOT_OBSERVED"

        hls_keys = parsed.get("keys", []) if parsed.get("format") == "HLS" else []
        def _key_url_identity(value):
            try:
                p = urlsplit(str(value or ""))
                return (p.scheme.lower(), p.netloc.lower(), p.path)
            except Exception:
                return None
        key_diagnostics = []
        for key in hls_keys:
            key_uri = key.get("uri")
            identity = _key_url_identity(key_uri)
            matching = []
            if identity:
                for observed_event in events:
                    observed_data = observed_event.get("data") or {}
                    observed_url = observed_data.get("url") or observed_data.get("request_url")
                    if _key_url_identity(observed_url) == identity and observed_event.get("event_type") in (
                            "NETWORK_REQUEST", "NETWORK_RESPONSE", "NETWORK_REQUEST_FAILED"):
                        matching.append(observed_event)
            request_ids = [((x.get("data") or {}).get("request_id")) for x in matching
                           if x.get("event_type") == "NETWORK_REQUEST" and (x.get("data") or {}).get("request_id")]
            response_events = [x for x in matching if x.get("event_type") == "NETWORK_RESPONSE"]
            failed_events = [x for x in matching if x.get("event_type") == "NETWORK_REQUEST_FAILED"]
            status_values = [((x.get("data") or {}).get("status")) for x in response_events]
            key_diagnostics.append({
                "method": key.get("method"), "key_format": key.get("key_format", "identity"),
                "key_uri": key_uri, "key_uri_fingerprint": key.get("uri_fingerprint"),
                "key_uri_query_present": key.get("uri_query_present", False),
                "iv": key.get("iv"), "iv_present": key.get("iv_present", False),
                "declaration_scope": key.get("scope", key.get("tag")),
                "request_observation": "RESPONSE_OBSERVED" if response_events else (
                    "REQUEST_OBSERVED" if request_ids else ("REQUEST_FAILED_OBSERVED" if failed_events else "NOT_OBSERVED")),
                "access_status": (f"HTTP_{status_values[-1]}" if status_values else (
                    "REQUEST_FAILED" if failed_events else "UNKNOWN_NOT_TESTED")),
                "request_ids": request_ids,
                "response_observed_count": len(response_events),
                "key_bytes_captured": False,
            })
        item = {
            "manifest_id": f"manifest-{event.get('sequence', len(download_items)+1)}",
            "event_sequence": event.get("sequence"), "request_id": request_id,
            "site": d.get("page_site_at_event") or url_host(d.get("page_url_at_event")),
            "page": {"url": d.get("page_url_at_event"), "title": d.get("page_title_at_event"),
                     "frame_url": d.get("frame_url_at_event"), "page_id": d.get("page_id"), "frame_id": d.get("frame_id")},
            "source": {"url": manifest_url, "content_type": d.get("content_type"),
                       "captured_bytes": d.get("manifest_body_bytes"), "http_status": source_status},
            "player": player_relation, "stream": parsed,
            "key_diagnostics": key_diagnostics,
            "validation": {"download_status": download_status, "declared_resource_count": len(child_validation),
                "media_mime_supported_count": observed_media, "non_media_mime_count": observed_nonmedia,
                "binary_unverified_count": observed_binary, "not_observed_count": unobserved,
                "unexpanded_dash_template_count": len(unexpanded_dash_templates),
                "unexpanded_dash_templates": unexpanded_dash_templates,
                "resources": child_validation,
                "segment_size_analysis": {
                    "manifest_declared_segment_count": len(dict.fromkeys(segment_urls)),
                    "segments_with_observed_content_length": len(known_segment_sizes),
                    "content_length_coverage_ratio": round(segment_size_coverage, 4) if segment_size_coverage is not None else None,
                    "sum_of_observed_segment_content_lengths_bytes": segment_size_sum if known_segment_sizes else None,
                    "sum_status": "PARTIAL_OBSERVED_SEGMENT_SUM" if known_segment_sizes and len(known_segment_sizes) < len(set(segment_urls)) else ("ALL_DECLARED_SEGMENT_RESPONSES_HAVE_CONTENT_LENGTH" if known_segment_sizes and segment_size_coverage == 1 else "NO_SEGMENT_SIZE_EVIDENCE"),
                    "segments": segment_validation,
                    "limitations": ["합계는 관측된 세그먼트 응답 Content-Length의 합이며 전체 영상 파일 크기와 동일하다고 보장하지 않음.", "206/Content-Range 응답은 전체 세그먼트가 아닌 일부 바이트일 수 있음.", "미관측 세그먼트, 중복 요청, 라이브 재생 구간, 초기화 데이터 및 컨테이너 오버헤드는 별도임."]
                },
                "scope_note": "Browser-observed response metadata only. Media segment bodies are not captured; MIME evidence is not byte-signature verification."},
            "authorization_note": "Only use streams you are authorized to download. DRM/access-control bypass is not performed.",
        }
        download_items.append(item)
        stream_relationships.append({"manifest_id": item["manifest_id"], "request_id": request_id,
            "stream_format": parsed.get("format"), "playlist_type": parsed.get("playlist_type"),
            "page": item["page"], "player": player_relation,
            "tracks": {"variants": parsed.get("variants", []), "renditions": parsed.get("renditions", []),
                       "dash_tracks": parsed.get("tracks", [])},
            "child_resources": [{"url": x["url"], "validation_status": x["validation_status"], "request_id": x.get("request_id")} for x in child_validation]})
        validation_items.append({"manifest_id": item["manifest_id"], "manifest_url": manifest_url,
            "download_status": download_status,
            "counts": {"declared_resource_count": len(child_validation), "media_mime_supported_count": observed_media,
                       "non_media_mime_count": observed_nonmedia, "binary_unverified_count": observed_binary,
                       "not_observed_count": unobserved, "unexpanded_dash_template_count": len(unexpanded_dash_templates)}})

    download_manifest = {
        "schema_version": "1.2", "producer": "VideoInspector V3", "build": "v21",
        "purpose": "Offline analysis output for a future separate downloader; this file does not perform downloads.",
        "manifest_count": len(download_items), "manifests": download_items,
    }
    download_dir = session_dir / "download"
    download_dir.mkdir(exist_ok=True)
    (download_dir / "download_manifest.json").write_text(json.dumps(download_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (download_dir / "stream_relationships.json").write_text(json.dumps({"schema_version": "1.0", "relationships": stream_relationships}, ensure_ascii=False, indent=2), encoding="utf-8")
    (download_dir / "validation_report.json").write_text(json.dumps({"schema_version": "1.0", "manifest_count": len(validation_items), "items": validation_items}, ensure_ascii=False, indent=2), encoding="utf-8")
    summary["download_analysis"] = {
        "manifest_count": len(download_items),
        "parsed_manifest_count": sum(1 for x in download_items if (x.get("stream") or {}).get("status") == "PARSED"),
        "player_linked_manifest_count": sum(1 for x in download_items if (x.get("player") or {}).get("player_id")),
        "media_mime_supported_resource_count": sum(x.get("validation", {}).get("media_mime_supported_count", 0) for x in download_items),
        "non_media_resource_count": sum(x.get("validation", {}).get("non_media_mime_count", 0) for x in download_items),
        "byte_signature_verified_count": 0,
        "note": "V16 records browser-observed response metadata; it does not capture media segment bodies or claim byte-signature verification."
    }

    analysis_status = build_analysis_status(
        session_dir, events, files, parse_errors, sequence_gaps, summary,
        media_analysis, resource_analysis, audit, download_items
    )
    summary["analysis_status"] = {
        "overall_status": analysis_status["overall_status"],
        "raw_files_read": analysis_status["raw_file_coverage"]["files_read"],
        "raw_files_found": analysis_status["raw_file_coverage"]["files_found"],
        "parsed_events": analysis_status["raw_file_coverage"]["parsed_events"],
        "issues_count": len(analysis_status["issues_and_errors"]),
        "follow_up_items": len(analysis_status["analysis_needed"]),
    }

    # V22: evidence-led thumbnail inventory, ad/tab flow and actionable download diagnosis.
    thumbnail_items = []
    ad_flow_events = []
    tab_rows = {}
    for ev in events:
        ed = ev.get("data") or {}
        et = ev.get("event_type")
        if et in {"PLAYER_OBSERVATION", "PLAYER_STATE", "PLAYER_PLAYING", "PLAYER_SEEKING"}:
            for asset in ed.get("thumbnail_assets", []) or []:
                role = asset.get("thumbnail_role_hint") or "IMAGE_UNKNOWN"
                thumbnail_items.append({
                    "page_id": ed.get("page_id"), "frame_id": ed.get("frame_id"),
                    "page_url": ed.get("page_url"), "frame_url": ed.get("frame_url"),
                    "player_id": ed.get("player_id"), "role": role, **asset,
                    "evidence": "DOM_IMAGE_OR_PICTURE_SOURCE",
                    "capture_status": "REFERENCE_OBSERVED_NOT_DOWNLOADED",
                })
            for track in ed.get("text_tracks", []) or []:
                src = track.get("src") or ""
                if src:
                    thumbnail_items.append({
                        "page_id": ed.get("page_id"), "frame_id": ed.get("frame_id"),
                        "page_url": ed.get("page_url"), "frame_url": ed.get("frame_url"),
                        "role": "TIMED_TEXT_OR_WEBVTT_SUPPORT", "src": src,
                        "track": track, "evidence": "HTML_TRACK_ELEMENT",
                        "capture_status": "REFERENCE_OBSERVED_NOT_DOWNLOADED",
                    })
            for ui in ed.get("ad_ui_elements", []) or []:
                ad_flow_events.append({"sequence": ev.get("sequence"), "timestamp": ev.get("timestamp"),
                    "event_type": "AD_OR_SKIP_UI_OBSERVED", "page_id": ed.get("page_id"),
                    "frame_id": ed.get("frame_id"), "page_url": ed.get("page_url"), "ui": ui})
        if et in {"PAGE_CREATED", "PAGE_OPENED_FROM_PAGE", "PAGE_POPUP_EVENT", "PAGE_FOCUS_CHANGED",
                  "PAGE_VISIBILITY_CHANGED", "PAGE_CLOSED", "PAGE_DOMCONTENTLOADED", "PAGE_LOAD"}:
            ad_flow_events.append({"sequence": ev.get("sequence"), "timestamp": ev.get("timestamp"),
                "event_type": et, "data": ed})
        if ed.get("page_id"):
            row = tab_rows.setdefault(ed.get("page_id"), {"page_id": ed.get("page_id"),
                "page_url": ed.get("page_url") or ed.get("url"), "opener_page_id": ed.get("opener_page_id"),
                "created": False, "closed": False, "focus_states": [], "visibility_states": []})
            if et == "PAGE_CREATED": row["created"] = True
            if et == "PAGE_CLOSED": row["closed"] = True
            if et in {"PAGE_FOCUS_OBSERVED", "PAGE_FOCUS_CHANGED"}: row["focus_states"].append(ed.get("has_focus"))
            if et in {"PAGE_VISIBILITY_OBSERVED", "PAGE_VISIBILITY_CHANGED"}: row["visibility_states"].append(ed.get("visibility_state"))

    # Include image and timed-text network requests even when the DOM did not expose them.
    for res in resource_inventory:
        u = str(res.get("url") or "")
        low = u.lower()
        if res.get("category") == "IMAGE" or low.split("?", 1)[0].endswith((".vtt", ".webvtt")):
            role = "TIMED_TEXT_OR_WEBVTT_SUPPORT" if low.split("?", 1)[0].endswith((".vtt", ".webvtt")) else "IMAGE_UNKNOWN"
            if any(k in low for k in ("storyboard", "sprite", "tile")): role = "STORYBOARD_IMAGE"
            elif any(k in low for k in ("poster", "cover")): role = "POSTER_THUMBNAIL"
            elif any(k in low for k in ("seek", "preview", "thumb")): role = "SEEK_PREVIEW_CANDIDATE"
            elif any(k in low for k in ("ad", "advert", "banner")): role = "AD_IMAGE_CANDIDATE"
            thumbnail_items.append({"page_id": res.get("page_id"), "page_url": res.get("page_url_at_event"),
                "frame_url": res.get("frame_url_at_event"), "role": role, "src": u,
                "content_type": res.get("content_type"), "status": res.get("status"),
                "size_bytes": res.get("file_size_bytes"), "evidence": "NETWORK_RESOURCE",
                "capture_status": "REQUEST_OBSERVED_BODY_NOT_CAPTURED"})

    # Parse captured WebVTT cues into timeline-to-image relationships (including xywh sprite fragments).
    webvtt_cues = []
    for ev in events:
        ed = ev.get("data") or {}
        encoded = ed.get("timed_text_body_base64")
        if not encoded:
            continue
        try:
            body = base64.b64decode(encoded).decode("utf-8-sig", errors="replace")
        except Exception:
            continue
        cue_time = None
        for line in body.splitlines():
            line = line.strip()
            if "-->" in line:
                cue_time = line
                continue
            if cue_time and line and not line.startswith(("WEBVTT", "NOTE", "STYLE", "REGION")):
                image_ref = line
                sprite = re.search(r"#xywh=(\d+),(\d+),(\d+),(\d+)", image_ref, re.I)
                cue = {"page_id": ed.get("page_id"), "frame_id": ed.get("frame_id"),
                    "page_url": ed.get("page_url_at_event") or ed.get("page_url"),
                    "vtt_url": ed.get("request_url") or ed.get("url"),
                    "time_range": cue_time, "image_reference": image_ref,
                    "image_url_resolved": urljoin(ed.get("request_url") or ed.get("url") or "", image_ref.split("#", 1)[0]),
                    "sprite_coordinates": {"x": int(sprite.group(1)), "y": int(sprite.group(2)),
                        "width": int(sprite.group(3)), "height": int(sprite.group(4))} if sprite else None,
                    "evidence": "CAPTURED_WEBVTT_CUE"}
                webvtt_cues.append(cue)
                thumbnail_items.append({"page_id": cue["page_id"], "frame_id": cue["frame_id"],
                    "page_url": cue["page_url"], "role": "STORYBOARD_IMAGE" if sprite else "SEEK_PREVIEW_CANDIDATE",
                    "src": image_ref, "image_url_resolved": cue["image_url_resolved"], "time_range": cue_time, "sprite_coordinates": cue["sprite_coordinates"],
                    "vtt_url": cue["vtt_url"], "evidence": "WEBVTT_CUE_REFERENCE",
                    "capture_status": "REFERENCE_PARSED_IMAGE_BYTES_NOT_CAPTURED"})
                cue_time = None
    # Deduplicate repeated polling observations without losing different dimensions/contexts.
    thumb_seen = set(); unique_thumbnails = []
    for item in thumbnail_items:
        key = (item.get("page_id"), item.get("frame_id"), item.get("src"), item.get("role"), item.get("width"), item.get("height"))
        if key not in thumb_seen:
            thumb_seen.add(key); unique_thumbnails.append(item)
    thumbnail_analysis = {"count": len(unique_thumbnails), "items": unique_thumbnails,
        "webvtt_cue_count": len(webvtt_cues), "webvtt_cues": webvtt_cues,
        "note": "V22 observes DOM image/track references, parses captured WebVTT cue time ranges and xywh sprite coordinates, and records image network metadata. Image bytes/crops are not downloaded by the collector."}

    # Infer in-player ad phases conservatively from explicit ad-role/skip UI and media-source transitions.
    player_state_rows = defaultdict(list)
    for ev in events:
        if ev.get("event_type") not in {"PLAYER_STATE", "PLAYER_PLAYING", "PLAYER_ENDED", "PLAYER_SEEKING"}:
            continue
        ed = ev.get("data") or {}
        if ed.get("player_id"):
            player_state_rows[ed["player_id"]].append({"sequence": ev.get("sequence"), "timestamp": ev.get("timestamp"), **ed})
    in_player_ad_items = []
    for player_id, rows in player_state_rows.items():
        rows.sort(key=lambda x: x.get("sequence") or 0)
        previous = None
        for row in rows:
            role = str(row.get("media_role") or "").upper()
            if role == "AD_VIDEO":
                in_player_ad_items.append({"player_id": player_id, "page_id": row.get("page_id"),
                    "page_url": row.get("page_url"), "sequence": row.get("sequence"),
                    "classification": "AD_VIDEO_ROLE_CONFIRMED_BY_DOM_CONTEXT",
                    "src": row.get("src"), "current_time": row.get("currentTime"), "duration": row.get("duration")})
            if previous and row.get("src") and previous.get("src") and row.get("src") != previous.get("src"):
                in_player_ad_items.append({"player_id": player_id, "page_id": row.get("page_id"),
                    "page_url": row.get("page_url"), "sequence": row.get("sequence"),
                    "classification": "SAME_PLAYER_MEDIA_SOURCE_CHANGED",
                    "previous_src": previous.get("src"), "src": row.get("src"),
                    "previous_current_time": previous.get("currentTime"), "current_time": row.get("currentTime"),
                    "note": "광고→본 영상 또는 본 영상→광고 전환 후보. 광고 여부는 UI/네트워크/플레이어 문맥과 함께 확인해야 함."})
            previous = row
    for flow in ad_flow_events:
        if flow.get("event_type") == "AD_OR_SKIP_UI_OBSERVED":
            ui = flow.get("ui") or {}
            in_player_ad_items.append({"sequence": flow.get("sequence"), "page_id": flow.get("page_id"),
                "page_url": flow.get("page_url"),
                "classification": "SKIP_AD_UI_VISIBLE" if ui.get("skip_ui_hint") and ui.get("visible") else "AD_UI_HINT_OBSERVED",
                "skip_button_disabled": ui.get("disabled") if ui.get("skip_ui_hint") else None,
                "skip_aria_disabled": ui.get("aria_disabled"), "ui": ui,
                "note": "UI 문구/상태 기반 힌트이며 광고 재생 단계의 확정 판정은 아님."})
    ad_playback_analysis = {"count": len(in_player_ad_items), "items": in_player_ad_items,
        "note": "광고 분석은 본 영상 식별을 위한 보조 수단이다. 광고를 자동으로 클릭하거나 스킵하지 않는다."}
    if primary_video_candidates:
        ad_playback_analysis = {
            "count": 0,
            "items": [],
            "status": "SKIPPED_MAIN_VIDEO_IDENTIFIED",
            "note": "플레이어와 연결된 본 영상 후보가 확인되어 추가 광고 영상 분류를 생략함. 원본 광고/탭 이벤트는 JSONL에 그대로 보존됨.",
        }

    download_diagnostics = []
    for item in media_requests:
        category = item.get("category")
        dl = item.get("downloadability") or {}
        relation = item.get("player_relation") or {}
        response = item.get("response") or {}
        status = response.get("status", item.get("status"))
        reasons = []; next_steps = []
        try: http_ok = 200 <= int(status) < 300
        except (TypeError, ValueError): http_ok = False
        if category == "PLAYER_PLACEHOLDER":
            verdict = "PLAYER_PLACEHOLDER_NOT_TITLE_VIDEO"
            reasons.append("알려진 Plyr blank 초기화/빈 상태용 자산으로 분류됨")
            next_steps.append("동일 플레이어의 이후 HLS/DASH/MP4 요청을 player_source_trace.json에서 확인")
        elif category == "MEDIA_FILE" and http_ok:
            verdict = "DIRECT_FILE_CANDIDATE_TEST_REQUIRED"
            reasons.append("직접 미디어 파일로 보이는 응답이 확인됨")
            next_steps.append("별도 다운로드 검증에서 동일 URL과 필요한 요청 조건으로 실제 파일을 받아 파일 시그니처·재생 가능성을 확인")
        elif category == "MEDIA_MANIFEST" and http_ok:
            verdict = "STREAM_CANDIDATE_VALIDATION_REQUIRED"
            reasons.append("HLS/DASH 매니페스트 응답이 확인됨")
            next_steps.extend(["매니페스트의 변형 스트림·세그먼트·초기화 세그먼트·자막 참조를 확인", "필요한 쿠키·헤더·토큰 및 만료 조건 확인", "모든 필수 세그먼트 접근과 재생/병합 가능성 검증"])
        elif category in {"MEDIA_SEGMENT", "MEDIA_DATA"}:
            verdict = "MEDIA_DATA_PARTIAL_OR_DIRECT_CANDIDATE"
            reasons.append("미디어 데이터 또는 세그먼트 후보는 있으나 완전한 파일 확보 증거가 아님")
            next_steps.extend(["해당 요청이 본 영상 플레이어와 연결되는지 확인", "Content-Range·전체 크기·세그먼트 순서 및 누락 여부 확인", "인증·요청 헤더·만료 조건을 확인하고 전체 콘텐츠 검증"])
        elif "blob-url" in item.get("signals", []):
            verdict = "BLOB_SOURCE_UNRESOLVED"
            reasons.append("Blob URL은 브라우저 내부 참조이며 원본 네트워크 미디어 주소를 대신하지 않음")
            next_steps.extend(["동일 페이지·프레임·재생 시간대의 HLS/DASH/MP4 요청과 연결", "MediaSource/SourceBuffer 및 세그먼트 관계 확인"])
        else:
            verdict = "INSUFFICIENT_MEDIA_EVIDENCE"
            reasons.append("현재 기록만으로 다운로드 대상 본 영상임을 입증하지 못함")
            next_steps.extend(["실제 재생 시점의 네트워크 요청·응답 추가 관찰", "광고/미리보기와 본 영상 전환 이벤트 및 플레이어 연결 확인"])
        if relation.get("confidence") not in {"CONFIRMED", "PROBABLE"}:
            reasons.append("플레이어와 미디어 요청의 연결 신뢰도가 낮거나 확인되지 않음")
            next_steps.append("페이지·프레임·플레이어 ID와 요청 시각을 대조해 연결 근거 확보")
        if not http_ok:
            reasons.append("성공한 2xx 응답이 확인되지 않았거나 응답 상태가 없음")
            next_steps.append("요청 실패 원인, 리다이렉트, 접근 제한 및 인증 상태 확인")
        if item.get("category") == "MEDIA_MANIFEST" and item.get("manifest_body_capture") == "FAILED":
            next_steps.append("매니페스트 본문 수집 실패 원인을 확인하고 본문을 다시 확보")
        download_diagnostics.append({"request_id": item.get("request_id"), "url": item.get("url"),
            "page_title": item.get("page_title_at_event") or item.get("page_title"), "category": category,
            "http_status": status, "player_relation_confidence": relation.get("confidence", "UNKNOWN"),
            "verdict": verdict, "download_confirmed": False, "reasons": reasons,
            "required_next_checks": list(dict.fromkeys(next_steps)),
            "important_limit": "네트워크 관측만으로 실제 다운로드 성공을 확정하지 않음. 별도 실제 파일 검증이 필요."})
    download_diagnostic_report = {"schema_version": "23.0", "media_candidate_count": len(download_diagnostics),
        "items": download_diagnostics,
        "overall_rule": "실제 다운로드 테스트와 파일 무결성/재생 검증 전에는 다운로드 성공으로 판정하지 않음."}

    outputs = {
        "thumbnail_analysis.json": thumbnail_analysis,
        "player_source_trace.json": {
            "known_player_placeholder_count": len(placeholder_items),
            "placeholder_items": player_source_trace,
            "primary_video_candidate_count": len(primary_video_candidates),
            "primary_video_candidates": [
                {
                    "request_id": x.get("request_id"), "url": x.get("url"),
                    "category": x.get("category"), "content_type": x.get("content_type"),
                    "http_status": (x.get("response") or {}).get("status", x.get("status")),
                    "player_relation": x.get("player_relation"),
                    "playback": x.get("playback"),
                    "downloadability": x.get("downloadability"),
                    "timestamp": x.get("timestamp"),
                } for x in primary_video_candidates
            ],
            "decision_rule": "known player placeholder is excluded from primary video ranking; successful player-linked manifests/media/segments are prioritized.",
        },
        "download_diagnostics.json": download_diagnostic_report,
        "in_player_ad_analysis.json": ad_playback_analysis,
        "tab_ad_flow_analysis.json": {"tabs": list(tab_rows.values()), "events": ad_flow_events,
            "note": "Opener, 생성/종료, 포커스 및 visibility 이벤트를 보존한다. 브라우저 자동화가 포커스 상태를 놓칠 수 있으므로 TAB_FOREGROUND/BACKGROUND는 관측된 상태에 한해 판정한다."},
        "summary.json": summary,
        "analysis_status.json": analysis_status,
        "media_analysis.json": media_analysis,
        "resource_inventory.json": resource_analysis,
        "patterns.json": patterns,
        "player_analysis.json": player_analysis,
        "relationships.json": relationships,
        "popup_analysis.json": popup_analysis,
        "frame_analysis.json": frame_analysis,
        "collection_audit.json": audit,
        "timeline.json": {"events": timeline},
        "issues_summary.json": issue_index["summary"],
    }

    for name, obj in outputs.items():
        (analysis_dir / name).write_text(
            json.dumps(obj, ensure_ascii=False, indent=2, default=str),
            encoding="utf-8",
        )

    report = make_report(
        summary,
        media_analysis,
        patterns,
        player_analysis,
        relationships,
        popup_analysis,
        frame_analysis,
        audit,
    )
    report = append_status_to_markdown(report, analysis_status)
    report += "\n\n## 자동 이슈 인덱스 (V29)\n\n"
    report += f"- 감지 이슈: {issue_index['summary']['issue_count']}개\\n"
    report += f"- 원본 JSONL 파일 인덱스: {issue_index['summary']['raw_files_indexed']}개\\n"
    report += f"- 이슈 상세: `analysis/issues/issues.jsonl`\\n"
    report += f"- 파일 지문: `analysis/issues/file_inventory.json`\\n"
    report += "- 이슈는 조사 시작점을 제공하며, 원인 확정이나 원본 이벤트 대체 자료가 아닙니다.\\n"
    report += "\n\n## V23 실제 재생 영상 추적 및 다운로드 가능성 진단\n\n"
    report += "실제 다운로드 및 파일 무결성 검증을 수행하지 않았다면 다운로드 성공으로 단정하지 않습니다.\n\n"
    report += f"- 확인된 외부 사이트: {summary.get('external_site_count', len(summary.get('sites', [])))}개\\n"
    report += f"- 탭(Page 객체): {summary.get('tab_count', summary.get('pages', 0))}개\\n"
    report += f"- 고유 HTTP 페이지 URL: {summary.get('unique_page_url_count', 0)}개\\n"
    report += f"- 브라우저 내부 페이지: {summary.get('internal_browser_page_count', 0)}개\\n"
    report += f"- 알려진 플레이어 placeholder: {len(placeholder_items)}개 (본 영상 후보에서 제외)\\n"
    report += f"- 플레이어 연결 미디어 후보: {len(primary_video_candidates)}개\\n"
    report += "- `player_source_trace.json`에서 blank 자산 이후 같은 플레이어/프레임의 실제 미디어 요청을 확인하세요.\\n\\n"
    for diag in download_diagnostics[:150]:
        report += f"### {diag['verdict']} — {diag.get('page_title') or '페이지 제목 미확인'}\n\n"
        report += f"- 유형/HTTP: `{diag.get('category')}` / `{diag.get('http_status')}`\n"
        report += f"- 플레이어 연결: `{diag.get('player_relation_confidence')}`\n"
        report += "- 확인된 사항: " + ("; ".join(diag['reasons']) or "추가 근거 없음") + "\n"
        report += "- 다음에 필요한 확인: " + ("; ".join(diag['required_next_checks']) or "별도 확인 사항 없음") + "\n\n"
    report += "## V23 썸네일 및 광고/탭 분석\n\n"
    report += f"- 썸네일/이미지/트랙 참조: {thumbnail_analysis['count']}개\n"
    report += f"- 플레이어 내부 광고/스킵/소스 전환 후보: {ad_playback_analysis['count']}개\n"
    report += f"- 탭/광고 흐름 이벤트: {len(ad_flow_events)}개\n"
    report += "- 주의: 이미지 요청 관측은 이미지 바이트 저장 완료를 뜻하지 않으며, VTT cue 및 sprite 좌표 파싱 여부는 개별 증거로 확인해야 합니다.\n"
    (analysis_dir / "report.md").write_text(report, encoding="utf-8")

    html = make_html(
        summary,
        media_analysis,
        patterns,
        player_analysis,
        relationships,
        popup_analysis,
        frame_analysis,
        audit,
    )
    status_html = "<h2>분석 범위 및 완료 상태</h2><pre>" + escape(json.dumps(analysis_status, ensure_ascii=False, indent=2, default=str)) + "</pre>"
    v22_html = "<h2>V23 다운로드 진단</h2><pre>" + escape(json.dumps(download_diagnostic_report, ensure_ascii=False, indent=2, default=str)) + "</pre>"
    v22_html += "<h2>V23 썸네일 분석</h2><pre>" + escape(json.dumps(thumbnail_analysis, ensure_ascii=False, indent=2, default=str)) + "</pre>"
    v22_html += "<h2>V23 탭/광고 흐름</h2><pre>" + escape(json.dumps({"tabs": list(tab_rows.values()), "events": ad_flow_events}, ensure_ascii=False, indent=2, default=str)) + "</pre>"
    v22_html += "<h2>V23 플레이어 내부 광고</h2><pre>" + escape(json.dumps(ad_playback_analysis, ensure_ascii=False, indent=2, default=str)) + "</pre>"
    html = html.replace("</body>", status_html + v22_html + "</body>")
    (analysis_dir / "report.html").write_text(html, encoding="utf-8")

    # V36: summarize isolated video-tab and episode discovery evidence.
    # This is a derived view; authoritative raw JSONL events remain unchanged.
    try:
        separate_types = {"VIDEO_FRAME_CANDIDATE", "EPISODE_LINK_CANDIDATE",
                          "SEPARATE_TAB_OPEN_REQUESTED", "SEPARATE_TAB_OPEN_RESULT",
                          "SEPARATE_TAB_OPEN_FAILED", "SEPARATE_TAB_SCAN_FAILED",
                          "SEPARATE_TAB_PLAYBACK_STATUS", "SEPARATE_TAB_PLAYBACK_CHECK_FAILED",
                          "ORIGINAL_VS_SEPARATE_TAB_PLAYBACK_COMPARISON",
                          "PLAYER_EXECUTION_STRATEGY_SELECTED", "PAGE_MEDIA_ELEMENT_SOURCE"}
        separate_events = [e for e in events if e.get("event_type") in separate_types]
        by_type = Counter(e.get("event_type") for e in separate_events)
        candidates = [e.get("data", {}) for e in separate_events if e.get("event_type") == "VIDEO_FRAME_CANDIDATE"]
        episodes = [e.get("data", {}) for e in separate_events if e.get("event_type") == "EPISODE_LINK_CANDIDATE"]
        opened = [e.get("data", {}) for e in separate_events if e.get("event_type") == "SEPARATE_TAB_OPEN_RESULT"]
        failed = [e.get("data", {}) for e in separate_events if e.get("event_type") in ("SEPARATE_TAB_OPEN_FAILED", "SEPARATE_TAB_SCAN_FAILED", "SEPARATE_TAB_PLAYBACK_CHECK_FAILED")]
        playback = [e.get("data", {}) for e in separate_events if e.get("event_type") == "SEPARATE_TAB_PLAYBACK_STATUS"]
        comparisons = [e.get("data", {}) for e in separate_events if e.get("event_type") == "ORIGINAL_VS_SEPARATE_TAB_PLAYBACK_COMPARISON"]
        strategies = [e.get("data", {}) for e in separate_events if e.get("event_type") == "PLAYER_EXECUTION_STRATEGY_SELECTED"]
        separate_report = {
            "schema": "VideoInspector V3 V43 adaptive separate-tab analysis",
            "event_counts": dict(by_type),
            "video_frame_candidates": candidates,
            "episode_link_candidates": episodes,
            "separate_tab_results": opened,
            "playback_observations": playback,
            "original_vs_separate_comparisons": comparisons,
            "execution_strategy_diagnostics": strategies,
            "failures": failed,
            "summary": {"video_frame_candidates": len(candidates), "episode_link_candidates": len(episodes),
                        "tabs_opened": len(opened), "playback_observations": len(playback),
                        "playback_progress_confirmed": sum(1 for x in playback if x.get("playback_status") == "PLAYBACK_PROGRESS_CONFIRMED"),
                        "playing_observations": sum(1 for x in playback if x.get("playback_status") == "PLAYBACK_PROGRESS_CONFIRMED"),
                        "strategy_diagnoses": len(strategies), "failures": len(failed)},
            "limitations": ["iframe URL 후보 발견은 실제 영상임을 보증하지 않음",
                            "새 탭은 동일 BrowserContext를 사용하며, Referer는 원래 브라우저 요청에서 정확히 관측된 경우에만 재사용하고 관측되지 않은 값은 만들지 않음",
                            "부모 페이지 postMessage, JS 상태 및 사이트별 재생 전제는 별도 탭에서 보존되지 않을 수 있음",
                            "재생 성공은 currentTime 증가가 두 번의 관찰에서 확인된 경우에만 PLAYBACK_PROGRESS_CONFIRMED로 판정",
                            "회차 링크는 텍스트/URL 휴리스틱 후보이며 실제 회차 여부는 별도 확인 필요",
                            "회차 자동 실행은 기본 비활성화; 후보 수집만 수행"]}
        (analysis_dir / "separate_tab_analysis.json").write_text(json.dumps(separate_report, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
        def _st(v): return escape(json.dumps(v, ensure_ascii=False, indent=2, default=str))
        separate_html = "<!doctype html><html lang='ko'><meta charset='utf-8'><title>독립 영상 탭 분석</title><body style='font-family:Arial;max-width:1400px;margin:28px auto;line-height:1.5'><h1>독립 영상 탭 및 회차 탐색</h1><p>원본 JSONL에서 파생한 보고서입니다. URL 후보 발견과 실제 재생 성공은 구분됩니다.</p><h2>요약</h2><pre>" + _st(separate_report["summary"]) + "</pre><h2>영상 iframe 후보</h2><pre>" + _st(candidates) + "</pre><h2>회차 링크 후보</h2><pre>" + _st(episodes) + "</pre><h2>별도 탭 실행 결과</h2><pre>" + _st(opened) + "</pre><h2>재생 상태 관찰</h2><pre>" + _st(playback) + "</pre><h2>원본/별도 탭 비교</h2><pre>" + _st(comparisons) + "</pre><h2>적응형 방해 진단</h2><pre>" + _st(strategies) + "</pre><h2>실패 및 제한</h2><pre>" + _st({"failures": failed, "limitations": separate_report["limitations"]}) + "</pre><p><a href='report.html'>기본 분석</a> | <a href='quality_dashboard.html'>품질 현황</a></p></body></html>"
        (analysis_dir / "separate_tab_analysis.html").write_text(separate_html, encoding="utf-8")
    except Exception as exc:
        print(f"V37 독립 탭 보고서 생성 실패: {type(exc).__name__}: {exc}")

    # V50: explicit five-site x movie/drama evidence matrix.
    try:
        from site_media_matrix import build_site_media_matrix
        matrix_path, matrix = build_site_media_matrix(session_dir, events, media_requests)
        print(f"V50 사이트별 영화/드라마 증거표 저장: {matrix_path}")
        report += "\n\n## V50 사이트별 영화·드라마 수집 현황\n\n"
        report += "영화와 드라마를 분리하고, 관찰·정보 확보·다운로드 가능성·실제 다운로드를 구분합니다.\n\n"
        for site_row in matrix["sites"]:
            report += (f"- **{site_row['site']}**: 페이지 이벤트 {site_row['page_events']}, "
                       f"플레이어 {site_row['player_events']}, 미디어 후보 {site_row['media_candidates']}, "
                       f"회차 링크 후보 {site_row['episode_link_candidates']}\n")
            report += (f"  - 영화: `{site_row['movie']['status']}` / 드라마: "
                       f"`{site_row['drama']['status']}` / 다운로드: `{site_row['download_status']}`\n")
        (analysis_dir / "report.md").write_text(report, encoding="utf-8")
    except Exception as exc:
        print(f"V50 사이트별 영화/드라마 증거표 생성 실패: {type(exc).__name__}: {exc}")

    # V37 quality center plus request-context and playback verification.
    try:
        from quality_center import build_quality_report
        quality = build_quality_report(analysis_dir, PROJECT_ROOT / "downloads")
        print(f"V37 품질 검증: {quality['summary']['check_count']}개 항목 / 검토 {quality['summary']['review_count']}개")
        print(f"검증 페이지: {analysis_dir / 'quality_dashboard.html'}")
    except Exception as exc:
        print(f"V37 품질 보고서 생성 실패: {type(exc).__name__}: {exc}")
    # V56: standards-based HAR metadata export; original JSONL remains authoritative.
    try:
        from har_export import export_har
        har_path, har_count = export_har(session_dir, redact=True)
        print(f"HAR 1.2 내보내기: {har_path} ({har_count} entries, credentials/query redacted)")
    except Exception as exc:
        print(f"HAR 내보내기 실패: {type(exc).__name__}: {exc}")
    return analysis_dir, summary


def build_analysis_status(session_dir, events, files, parse_errors, sequence_gaps,
                          summary, media_analysis, resource_analysis, audit, download_items):
    """Create an evidence-based account of what was read, analyzed, and remains unknown."""
    session_dir = Path(session_dir)
    file_rows = []
    total_bytes = 0
    total_lines = 0
    for fp in files:
        try:
            size = fp.stat().st_size
            line_count = 0
            with fp.open("rb") as stream:
                for _ in stream:
                    line_count += 1
            total_bytes += size
            total_lines += line_count
            file_rows.append({"file": str(fp.relative_to(session_dir)), "read_status": "READ",
                              "size_bytes": size, "line_count_including_blank": line_count})
        except Exception as exc:
            file_rows.append({"file": str(fp.relative_to(session_dir)), "read_status": "READ_ERROR",
                              "error": f"{type(exc).__name__}: {exc}"})

    seqs = [e.get("sequence") for e in events if isinstance(e.get("sequence"), int)]
    duplicate_sequences = sorted(x for x, count in Counter(seqs).items() if count > 1)
    missing_sequence_events = sum(1 for e in events if not isinstance(e.get("sequence"), int))
    media_items = media_analysis.get("items", [])
    category_counts = Counter(x.get("category", "UNKNOWN") for x in media_items)
    manifests = [x for x in download_items if (x.get("stream") or {}).get("format") or
                 "mpegurl" in str((x.get("source") or {}).get("content_type") or "").lower()]
    direct_files = [x for x in media_items if x.get("category") == "MEDIA_FILE"]
    segments = [x for x in media_items if x.get("category") == "MEDIA_SEGMENT"]
    media_data = [x for x in media_items if x.get("category") == "MEDIA_DATA"]

    video_rows = []
    for x in media_items:
        if x.get("category") not in {"MEDIA_FILE", "MEDIA_DATA", "MEDIA_SEGMENT", "MEDIA_MANIFEST"}:
            continue
        resp = x.get("response") or {}
        dl = x.get("downloadability") or {}
        relation = x.get("player_relation") or {}
        video_rows.append({
            "title_or_page_title": (x.get("site_relation") or {}).get("page_title") or x.get("page_title_at_event"),
            "file_name": x.get("resource_file_name") or x.get("url", "").split("?", 1)[0].rsplit("/", 1)[-1] or None,
            "url": x.get("url"), "url_path": urlsplit(str(x.get("url") or "")).path,
            "category": x.get("category"), "extension": x.get("extension"),
            "content_type": resp.get("content_type") or x.get("content_type"),
            "codec": x.get("codec") or x.get("codecs") or "UNKNOWN",
            "resolution": x.get("resolution") or "UNKNOWN",
            "http_status": resp.get("status", x.get("status")),
            "size_bytes": resp.get("content_length", x.get("file_size_bytes")),
            "size_evidence": "HTTP_CONTENT_LENGTH" if resp.get("content_length", x.get("file_size_bytes")) is not None else "NOT_OBSERVED",
            "player_id": relation.get("player_id"), "player_link_confidence": relation.get("confidence"),
            "download_candidate_status": dl.get("status", "NOT_ASSESSED"),
            "download_confidence": dl.get("confidence", "UNKNOWN"),
            "actual_file_download_test": "NOT_PERFORMED",
            "notes": ["Observed URL/metadata do not prove that a complete playable file was downloaded."]
        })

    # Record explicit anti-debug/devtool interstitial evidence without attempting
    # to disable, evade, or interact with the site's protection controls.
    protection_markers = []
    protection_events = []
    for event in events:
        try:
            blob = json.dumps(event, ensure_ascii=False).lower()
        except Exception:
            continue
        markers = [marker for marker in ("disable-devtool", "cordclip", "not allowed")
                   if marker in blob]
        if markers:
            protection_markers.extend(markers)
            protection_events.append({
                "sequence": event.get("sequence"),
                "event_type": event.get("event_type"),
                "markers": sorted(set(markers))
            })
    protection_markers = sorted(set(protection_markers))

    issues = []
    if protection_markers:
        issues.append({
            "severity": "MEDIUM",
            "issue": "SITE_PROTECTION_INTERSTITIAL_INDICATED",
            "count": len(protection_events),
            "indicators": protection_markers,
            "meaning": "페이지 이벤트에 anti-devtool/protection interstitial 관련 문자열이 관측됨. 이것만으로 차단 원인이나 자동화 감지 여부를 확정하지 않음.",
            "next_required": "사이트가 정상 페이지 접근을 허용하는지 수동 확인. 보호 기능 우회나 비활성화는 수행하지 않음."
        })
    if parse_errors:
        issues.append({"severity": "HIGH", "issue": "JSONL_PARSE_ERRORS", "count": len(parse_errors),
                       "meaning": "일부 원본 이벤트 줄을 JSON으로 해석하지 못함", "next_required": "오류 파일과 줄 번호 확인 및 원본 복구"})
    if sequence_gaps:
        issues.append({"severity": "HIGH", "issue": "SEQUENCE_GAPS", "count": len(sequence_gaps),
                       "meaning": "이벤트 sequence 사이에 공백이 있음", "next_required": "저장 파일 누락 여부와 수집기 sequence 기록 대조"})
    if duplicate_sequences:
        issues.append({"severity": "HIGH", "issue": "DUPLICATE_SEQUENCE", "count": len(duplicate_sequences),
                       "meaning": "동일 sequence 값이 여러 번 나타남", "next_required": "중복 이벤트 및 파일 저장 경로 검증"})
    if audit.get("request_without_response"):
        issues.append({"severity": "MEDIUM", "issue": "REQUEST_WITHOUT_RESPONSE", "count": len(audit["request_without_response"]),
                       "meaning": "요청은 기록됐지만 응답이 연결되지 않음", "next_required": "실패 이벤트, 타임아웃, 탭 종료 및 수집 경계 이벤트 대조"})
    if audit.get("response_without_request") or audit.get("response_without_request_events_missing_id"):
        count = len(audit.get("response_without_request", [])) + audit.get("response_without_request_events_missing_id", 0)
        issues.append({"severity": "MEDIUM", "issue": "RESPONSE_WITHOUT_REQUEST", "count": count,
                       "meaning": "응답과 요청을 request_id로 연결하지 못함", "next_required": "request_id 보존 여부 및 리다이렉트/세션 이벤트 상관관계 확인"})
    if audit.get("failed_requests"):
        failed_events = [e for e in events if e.get("event_type") == "NETWORK_REQUEST_FAILED"]
        for e in failed_events[:100]:
            d = e.get("data") or {}
            issues.append({"severity": "MEDIUM", "issue": "NETWORK_REQUEST_FAILED",
                           "sequence": e.get("sequence"), "url": d.get("url") or d.get("request_url"),
                           "error": d.get("error_text") or d.get("error") or d.get("blocked_reason") or "원인 세부값 미수집",
                           "next_required": "동일 요청의 직전 request 이벤트와 실패 사유 필드 대조"})

    analyses = [
        {"item": "원본 JSONL 파일 읽기", "status": "COMPLETE" if len(file_rows) == len(files) and not any(x["read_status"] != "READ" for x in file_rows) else "PARTIAL",
         "files_found": len(files), "files_read": sum(x["read_status"] == "READ" for x in file_rows), "events_parsed": len(events),
         "bytes_read_from_files": total_bytes, "line_count_including_blank": total_lines},
        {"item": "JSON 파싱", "status": "COMPLETE" if not parse_errors else "PARTIAL", "errors": len(parse_errors)},
        {"item": "이벤트 순서/중복 검증", "status": "COMPLETE" if not sequence_gaps and not duplicate_sequences and not missing_sequence_events else "REVIEW",
         "sequence_gaps": len(sequence_gaps), "duplicate_sequence_values": len(duplicate_sequences), "events_without_sequence": missing_sequence_events},
        {"item": "네트워크 요청·응답 상관관계", "status": "COMPLETE" if not audit.get("request_without_response") and not audit.get("response_without_request") and not audit.get("response_without_request_events_missing_id") else "PARTIAL",
         "requests": audit.get("requests", 0), "responses": audit.get("responses", 0)},
        {"item": "플레이어 및 Manifest 분석", "status": "COMPLETE" if summary.get("players", 0) or summary.get("captured_manifest_count", 0) else "NO_EVIDENCE",
         "players": summary.get("players", 0), "manifest_count": summary.get("captured_manifest_count", 0),
         "parsed_manifests": sum(1 for x in download_items if (x.get("stream") or {}).get("status") == "PARSED")},
        {"item": "실제 파일 바이트/무결성 검증", "status": "NOT_PERFORMED", "reason": "V19/V20 관찰 데이터에는 미디어 세그먼트 본문 및 완성 파일 바이트 검증이 포함되지 않음"},
        {"item": "실제 다운로드 실행", "status": "NOT_PERFORMED", "reason": "분석 단계에서는 다운로드 실행 여부를 검증하지 않음"},
    ]

    recommendations = []
    if summary.get("captured_manifest_count", 0):
        declared = sum((x.get("validation") or {}).get("declared_resource_count", 0) for x in download_items)
        not_seen = sum((x.get("validation") or {}).get("not_observed_count", 0) for x in download_items)
        recommendations.append({"priority": "HIGH" if not_seen else "MEDIUM", "current_evidence": "Manifest가 수집/파싱됨",
            "missing_or_uncertain": f"Manifest 선언 리소스 {declared}개 중 미관측 {not_seen}개; 응답 MIME은 바이트 서명 검증이 아님",
            "next_data_needed": ["선언된 하위 리소스 URL과 실제 네트워크 요청 대조", "각 리소스의 상태·MIME·Content-Length·Content-Range", "리다이렉트 및 요청 ID 연결 정보"],
            "follow_on_checks": ["미관측 리소스가 수집 시간 범위 밖인지 확인", "세그먼트 순서와 플레이어/프레임 관계 확인", "초기화 세그먼트 및 변형 스트림 관계 확인"]})
    if not direct_files:
        recommendations.append({"priority": "HIGH", "current_evidence": "직접 파일형 MEDIA_FILE 후보가 관측되지 않음",
            "missing_or_uncertain": "Manifest/세그먼트/확장자 없는 미디어 요청 형태일 수 있어 직접 파일명과 전체 크기 확정 불가",
            "next_data_needed": ["Manifest 하위 리소스 관측", "응답 MIME 및 길이/범위 정보", "플레이어 currentSrc와 네트워크 요청의 시간·프레임 연결"],
            "follow_on_checks": ["개별 리소스가 영상 본체인지 보조 데이터인지 분류", "세그먼트 전체 집합과 총량 추정 가능 여부 검증"]})
    if not video_rows:
        recommendations.append({"priority": "HIGH", "current_evidence": "미디어 파일/데이터/세그먼트/Manifest 후보가 분석 결과에 없음",
            "missing_or_uncertain": "현재 이벤트에서 미디어 요청의 식별 근거를 확보하지 못함",
            "next_data_needed": ["재생 시작 전후 네트워크 이벤트", "플레이어 src/currentSrc 및 frame_id/page_id", "Manifest 응답 본문 또는 메타데이터"],
            "follow_on_checks": ["미디어 요청이 worker/service worker 등 관측 범위 밖인지 확인", "플레이어가 blob URL을 사용하는 경우 생성 원천 추적"]})

    return {
        "schema_version": "1.1", "producer": "VideoInspector V3", "build": "v21",
        "overall_status": "REVIEW_REQUIRED" if issues or recommendations else "ANALYSIS_COMPLETE_WITH_SCOPE_LIMITS",
        "source_of_truth": "원본 events_*.jsonl 전체 파일. 이 보고서는 해당 파일을 분석기가 실제로 읽은 범위와 분석 결과를 기록함.",
        "raw_file_coverage": {"files_found": len(files), "files_read": sum(x["read_status"] == "READ" for x in file_rows),
            "parsed_events": len(events), "raw_bytes": total_bytes, "line_count_including_blank": total_lines,
            "file_details": file_rows, "parse_errors": parse_errors},
        "analysis_items": analyses,
        "event_integrity": {"sequence_gaps": sequence_gaps, "duplicate_sequences": duplicate_sequences,
            "events_without_sequence": missing_sequence_events},
        "media_summary": {"category_counts": dict(category_counts), "direct_file_candidates": len(direct_files),
            "manifest_candidates": len(manifests), "segment_candidates": len(segments), "media_data_candidates": len(media_data),
            "actual_download_tests": 0, "video_file_details": video_rows},
        "issues_and_errors": issues,
        "site_protection_indicators": {"detected": bool(protection_markers), "markers": protection_markers, "events": protection_events},
        "analysis_needed": recommendations,
        "scope_notes": ["다운로드 후보 점수/HTTP 응답 성공은 완전한 파일 다운로드 성공을 의미하지 않음.",
            "Content-Length는 해당 응답의 크기이며 전체 영상 크기와 동일하다고 단정하지 않음.",
            "HLS/DASH 세그먼트 크기의 합은 미관측 세그먼트·중복·암호화·컨테이너 오버헤드 때문에 전체 영상 크기와 다를 수 있음.",
            "코덱·해상도·프레임레이트는 실제 미디어 바이트나 신뢰할 수 있는 메타데이터가 없으면 UNKNOWN으로 둠.",
            "GOOD 수집 품질은 기본 이벤트 무결성만 뜻하며 모든 미디어 경로의 관측 완전성을 보장하지 않음."]
    }


def append_status_to_markdown(report_text, status):
    lines = [report_text, "", "## 분석 범위 및 완료 상태", "",
        f"- 전체 상태: **{status['overall_status']}**",
        f"- 원본 JSONL: {status['raw_file_coverage']['files_read']}/{status['raw_file_coverage']['files_found']}개 읽음",
        f"- 파싱 이벤트: {status['raw_file_coverage']['parsed_events']:,}개",
        f"- 원본 파일 용량: {format_file_size(status['raw_file_coverage']['raw_bytes'])}",
        f"- JSON 파싱 오류: {len(status['raw_file_coverage']['parse_errors'])}개",
        f"- Sequence 누락/중복/공백: {status['event_integrity']['events_without_sequence']} / {len(status['event_integrity']['duplicate_sequences'])} / {len(status['event_integrity']['sequence_gaps'])}", "",
        "### 분석 항목별 상태", ""]
    for x in status['analysis_items']:
        lines.append(f"- **{x['status']}** — {x['item']}: {json.dumps({k:v for k,v in x.items() if k not in {'item','status'}}, ensure_ascii=False)}")
    protection = status.get("site_protection_indicators") or {}
    if protection.get("detected"):
        lines += ["", "### 사이트 보호/접근 제한 징후", "",
                  f"- 관측 문자열: {', '.join(protection.get('markers', []))}",
                  f"- 관련 이벤트 수: {len(protection.get('events', []))}",
                  "- 주의: 보호 기능의 존재 정황이며, 자동화 감지 또는 차단 원인을 단정하지 않습니다. 우회/비활성화는 수행하지 않습니다."]
    lines += ["", "### 실제 영상/미디어 파일 정보", "", "| 구분 | 파일명 | URL 경로 | 크기 | MIME | 코덱 | 해상도 | HTTP | 플레이어 | 후보 판정 | 실제 다운로드 테스트 |", "|---|---|---|---:|---|---|---|---:|---|---|---|"]
    for x in status['media_summary']['video_file_details']:
        lines.append("| {category} | {name} | {path} | {size} | {mime} | {codec} | {resolution} | {http} | {player} | {candidate} | {tested} |".format(
            category=x.get('category'), name=x.get('file_name') or 'UNKNOWN', path=x.get('url_path') or 'UNKNOWN', size=format_file_size(x.get('size_bytes')),
            mime=x.get('content_type') or 'UNKNOWN', codec=x.get('codec') or 'UNKNOWN', resolution=x.get('resolution') or 'UNKNOWN',
            http=x.get('http_status') or 'UNKNOWN', player=x.get('player_id') or 'UNLINKED',
            candidate=x.get('download_candidate_status'), tested=x.get('actual_file_download_test')))
    if not status['media_summary']['video_file_details']:
        lines.append("| 미디어 후보 없음 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT_FOUND | NOT_PERFORMED |")
    lines += ["", "### 오류 및 확인 필요 사항", ""]
    if status['issues_and_errors']:
        for x in status['issues_and_errors']:
            lines.append(f"- **{x.get('severity')} / {x.get('issue')}**: {x.get('meaning') or x.get('error') or ''}; 다음 확인: {x.get('next_required') or '원본 이벤트 대조'}")
    else:
        lines.append("- 현재 자동 검사에서 명시적 무결성 오류가 발견되지 않음.")
    lines += ["", "### 추가 분석이 필요한 내용 및 다음에 필요한 데이터", ""]
    for i, x in enumerate(status['analysis_needed'], 1):
        lines += [f"#### {i}. 우선순위 {x['priority']}", f"- 현재 근거: {x['current_evidence']}", f"- 미확인/부족: {x['missing_or_uncertain']}",
                  "- 필요한 데이터:"]
        lines += [f"  - {v}" for v in x['next_data_needed']]
        lines.append("- 다음 연쇄 확인:")
        lines += [f"  - {v}" for v in x['follow_on_checks']]
    lines += ["", "### 해석 시 주의사항", ""]
    lines += [f"- {x}" for x in status['scope_notes']]
    lines += ["", "### 원본 JSONL 파일별 읽기 현황", "", "| 파일 | 상태 | 크기 | 줄 수 |", "|---|---|---:|---:|"]
    for x in status['raw_file_coverage']['file_details']:
        lines.append(f"| `{x['file']}` | {x['read_status']} | {format_file_size(x.get('size_bytes'))} | {x.get('line_count_including_blank','UNKNOWN')} |")
    return "\n".join(lines) + "\n"


def make_report(summary, media, patterns, players, rels, popups, frames, audit):
    lines = [
        "# VideoInspector V3 분석 보고서",
        "",
        f"- 이벤트: {summary['event_count']}",
        f"- 사이트: {len(summary['sites'])}",
        f"- 페이지/탭: {summary['pages']}",
        f"- 프레임: {summary['frames']}",
        f"- Player: {summary['players']}",
        f"- 관측 리소스 인벤토리: {summary.get('resource_inventory_count', 0)}",
        f"- 리소스 유형: {summary.get('resource_inventory_category_counts', {})}",
        f"- 미디어 후보 요청: {summary['media_request_candidates']}",
        f"- 응답 단독 미디어 후보: {summary.get('response_only_media_candidates', 0)}",
        f"- 실패 요청: {summary['failed_requests']}",
        f"- 수집 품질: {audit['collection_quality']}",
        f"- Manifest 분석: {summary.get('download_analysis', {})}",
        f"- 감사 경고: {audit.get('audit_flags', [])}",
        f"- PlayerObserver hard errors: {audit['player_frame_unavailable_events']}",
        f"- Navigation-skip events: {audit['player_frame_navigation_skipped_events']}",
        "",
        "## 사이트",
        "",
    ]
    lines += [f"- `{s}`" for s in summary["sites"]] or ["- 관찰된 사이트 없음"]

    lines += ["", "## 미디어 요청 상위 후보", ""]
    for x in media["items"][:100]:
        dl = x.get("downloadability") or {}
        site = x.get("site_relation") or {}
        playback = x.get("playback") or {}
        ad_review = x.get("ad_review") or {}
        lines.append(
            f"- `{x.get('category')}` `{x.get('status', (x.get('response') or {}).get('status'))}` "
            f"`{x.get('url')}` — {x.get('confidence')} / "
            f"file_name={x.get('resource_file_name') or 'UNKNOWN'} / size={x.get('file_size_display') or 'UNKNOWN'} / page_title={site.get('page_title') or 'UNKNOWN'} / "
            f"page_site={site.get('page_site')} / source_host={site.get('media_source_host')} / "
            f"player_context_duration={playback.get('player_context_duration_display') or 'UNKNOWN'} / "
            f"ad_review={ad_review.get('status')} / download={dl.get('status')} / player="
            f"{x.get('player_relation', {}).get('player_id') if x.get('player_relation') else None}"
        )
    if not media["items"]:
        lines.append("- 없음")

    lines += ["", "## Player", ""]
    for pid, p in players["players"].items():
        lines.append(
            f"- `{pid}` frame={p.get('frame_id')} src=`{p.get('src')}` "
            f"duration={p.get('duration')} currentTime={p.get('currentTime')} "
            f"role={p.get('media_role')} visibility={p.get('visibility_state')} "
            f"detected={p.get('detected_players')}"
        )
    if not players["players"]:
        lines.append("- native media/player 관찰 없음")

    lines += ["", "## 팝업/새 페이지 관계", ""]
    for x in popups["items"][:100]:
        lines.append(
            f"- `{x.get('opener_page_id')}` → `{x.get('child_page_id')}` "
            f"`{x.get('child_url')}` ({x.get('confidence')})"
        )
    if not popups["items"]:
        lines.append("- 없음")

    lines += [
        "",
        "## 패턴",
        "",
        f"- 반복 URL: {len(patterns['repeated_urls'])}",
        f"- 연속 번호 후보: {len(patterns['sequential_path_candidates'])}",
        f"- MIME 종류: {len(patterns['mime_counts'])}",
        "",
        "## 수집 감사",
        "",
        f"- request={audit['requests']} response={audit['responses']}",
        f"- request without response={len(audit['request_without_response'])}",
        f"- response without request={len(audit['response_without_request'])}",
        f"- request states={audit.get('request_state_counts', {})}",
        f"- sequence gaps={len(audit['sequence_gaps'])}",
        f"- parse errors={len(audit['parse_errors'])}",
        f"- PlayerObserver hard errors={audit['player_frame_unavailable_events']}",
        f"- navigation skips={audit['player_frame_navigation_skipped_events']}",
    ]
    return "\n".join(lines) + "\n"


def make_html(summary, media, patterns, players, rels, popups, frames, audit):
    def pre(obj):
        return escape(json.dumps(obj, ensure_ascii=False, indent=2, default=str))

    rows = []
    for x in media["items"][:500]:
        response = x.get("response") or {}
        dl = x.get("downloadability") or {}
        rows.append(
            "<tr>"
            f"<td>{escape(str(x.get('category')))}</td>"
            f"<td>{escape(str(x.get('confidence')))}</td>"
            f"<td>{escape(str((x.get('site_relation') or {}).get('page_site')))}<br>"
            f"<small>source: {escape(str((x.get('site_relation') or {}).get('media_source_host')))}</small></td>"
            f"<td><b>{escape(str(x.get('resource_file_name') or 'UNKNOWN'))}</b><br>"
            f"<small>{escape(str(x.get('file_size_display') or 'UNKNOWN'))}</small><br>"
            f"<code>{escape(str(x.get('url')))}</code></td>"
            f"<td>{escape(str((x.get('playback') or {}).get('player_context_duration_display')))}<br>"
            f"{escape(str((x.get('ad_review') or {}).get('status')))}</td>"
            f"<td>{escape(str((x.get('player_relation') or {}).get('player_id')))} / "
            f"{escape(str((x.get('player_relation') or {}).get('confidence')))}</td>"
            f"<td>{escape(str(response.get('status')))} "
            f"{escape(str(response.get('content_type')))}</td>"
            f"<td>{escape(str(dl.get('status')))} / "
            f"{escape(str(dl.get('confidence')))}</td>"
            f"<td>{escape(str((x.get('server_network') or {}).get('resolved_ips')))}</td>"
            "</tr>"
        )

    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>VideoInspector V3 Report</title>
<style>
body{{font-family:Arial,sans-serif;max-width:1600px;margin:30px auto;padding:0 20px;line-height:1.45}}
table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #ccc;padding:6px;vertical-align:top}}
code{{word-break:break-all}}
details{{margin:12px 0}}
</style>
</head>
<body>
<h1>VideoInspector V3 분석 보고서</h1>
<p>
이벤트 <b>{summary['event_count']}</b> · 사이트 {len(summary['sites'])} ·
페이지 {summary['pages']} · 프레임 {summary['frames']} ·
Player {summary['players']} · 미디어 후보 {summary['media_request_candidates']}
</p>
<p>
수집 품질: <b>{escape(str(audit['collection_quality']))}</b> ·
Manifest 분석: {escape(str(summary.get('download_analysis', {})))} ·
PlayerObserver hard errors: {audit['player_frame_unavailable_events']} ·
navigation skips: {audit['player_frame_navigation_skipped_events']}
</p>
<h2>사이트</h2>
<ul>{''.join('<li>'+escape(s)+'</li>' for s in summary['sites']) or '<li>없음</li>'}</ul>
<h2>미디어 후보</h2>
<table>
<tr><th>분류</th><th>신뢰도</th><th>연계 사이트 / 페이지 제목 / 송출 호스트</th><th>파일명 / 미디어 URL</th><th>영상 길이 / 광고 검토</th><th>Player 관계</th><th>응답</th><th>다운로드성</th><th>Resolved IP</th></tr>
{''.join(rows)}
</table>
<h2>Player</h2><pre>{pre(players)}</pre>
<h2>관계</h2><pre>{pre(rels)}</pre>
<h2>패턴</h2><pre>{pre(patterns)}</pre>
<h2>팝업</h2><pre>{pre(popups)}</pre>
<h2>프레임</h2><pre>{pre(frames)}</pre>
<h2>수집 감사</h2><pre>{pre(audit)}</pre>
</body>
</html>"""


def _main():
    if len(sys.argv) != 2:
        print("사용법: python analyze_results.py <session_result_directory>")
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"결과 폴더가 없습니다: {path}")
        return 2
    out, summary = analyze(path)
    print(f"분석 완료: {out}")
    print(
        f"이벤트={summary['event_count']} "
        f"사이트={len(summary['sites'])} "
        f"Player={summary['players']} "
        f"미디어후보={summary['media_request_candidates']}"
    )
    print(f"보고서: {out / 'report.html'}")
    return 0


def main():
    results_root = PROJECT_ROOT / "results"
    log = CommandLog(results_root)
    session_dir = Path(sys.argv[1]) if len(sys.argv) == 2 else None
    try:
        return _main()
    finally:
        path = log.finalize(session_dir if session_dir and session_dir.exists() else None)
        if path:
            print(f"CMD 기록 저장: {path}")


if __name__ == "__main__":
    raise SystemExit(main())
