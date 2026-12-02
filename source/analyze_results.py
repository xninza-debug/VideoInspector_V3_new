import json
import re
import socket
import sys
from collections import Counter, defaultdict
from datetime import datetime
from html import escape
from pathlib import Path
import base64
from manifest_analysis import parse_manifest
from urllib.parse import urlsplit, unquote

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
    files = sorted(Path(session_dir).glob("events_*.jsonl"))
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
                        errors.append({"file": fp.name, "line": lineno, "error": str(exc)})
        except Exception as exc:
            errors.append({"file": fp.name, "error": str(exc)})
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

    # Explicit auxiliary-resource types always win over weak media hints.
    if ct.startswith("image/") or ext in IMAGE_EXT or resource == "image":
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

        host = url_host(d.get("page_url") or d.get("frame_url") or d.get("url") or d.get("request_url"))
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
            "is_media_candidate": cat.startswith("MEDIA") or "blob-url" in signals,
        })

        if cat.startswith("MEDIA") or "blob-url" in signals:
            item = {
                "request_id": rid,
                "url": rd.get("url"),
                "method": rd.get("method"),
                "resource_type": rd.get("resource_type"),
                "page_id": rd.get("page_id"),
                "frame_id": rd.get("frame_id"),
                "page_url_at_event": rd.get("page_url"),
                "page_title_at_event": rd.get("page_title") or rd.get("title"),
                "page_site_at_event": url_host(rd.get("page_url")) if rd.get("page_url") else None,
                "frame_url_at_event": rd.get("frame_url"),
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
            "is_media_candidate": cat.startswith("MEDIA") or "blob-url" in signals,
            "correlation_status": "RESPONSE_WITHOUT_REQUEST_ID",
        })
        if not (cat.startswith("MEDIA") or "blob-url" in signals):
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
        elif item.get("category", "").startswith("MEDIA"):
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

    summary = {
        "session_dir": str(session_dir),
        "event_count": len(events),
        "event_type_counts": dict(by_type),
        "chunk_files": [f.name for f in files],
        "parse_errors": parse_errors,
        "sequence_gaps": sequence_gaps,
        "sites": sorted(sites_out),
        "pages": len(pages),
        "frames": len(frames),
        "players": len(players),
        "media_request_candidates": len(media_requests),
        "resource_inventory_count": len(resource_inventory),
        "captured_manifest_count": len(manifest_events),
        "resource_inventory_category_counts": dict(Counter(x["category"] for x in resource_inventory)),
        "response_only_media_candidates": sum(1 for x in media_requests if x.get("correlation_status") == "RESPONSE_WITHOUT_REQUEST_ID"),
        "failed_requests": len(failures),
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

    download_items = []
    for event in manifest_events:
        d = event.get("data") or {}
        try:
            raw = base64.b64decode(d.get("manifest_body_base64", ""), validate=True)
            text_body = raw.decode("utf-8-sig", errors="replace")
            parsed = parse_manifest(text_body, d.get("url") or d.get("request_url"), d.get("content_type"))
        except Exception as exc:
            parsed = {"status": "PARSE_ERROR", "error": f"{type(exc).__name__}: {exc}"}
        download_items.append({
            "manifest_id": f"manifest-{event.get('sequence', len(download_items)+1)}",
            "site": d.get("page_site_at_event") or url_host(d.get("page_url_at_event")),
            "page": {"url": d.get("page_url_at_event"), "title": d.get("page_title_at_event"), "frame_url": d.get("frame_url_at_event")},
            "source": {"url": d.get("url"), "content_type": d.get("content_type"), "captured_bytes": d.get("manifest_body_bytes")},
            "player": None,
            "stream": parsed,
            "authorization_note": "Only use streams you are authorized to download. DRM/access-control bypass is not performed.",
        })
    download_manifest = {
        "schema_version": "1.0",
        "producer": "VideoInspector V3",
        "purpose": "Offline analysis output for a future separate downloader; this file does not perform downloads.",
        "manifest_count": len(download_items),
        "manifests": download_items,
    }
    download_dir = session_dir / "download"
    download_dir.mkdir(exist_ok=True)
    (download_dir / "download_manifest.json").write_text(json.dumps(download_manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    outputs = {
        "summary.json": summary,
        "media_analysis.json": media_analysis,
        "resource_inventory.json": resource_analysis,
        "patterns.json": patterns,
        "player_analysis.json": player_analysis,
        "relationships.json": relationships,
        "popup_analysis.json": popup_analysis,
        "frame_analysis.json": frame_analysis,
        "collection_audit.json": audit,
        "timeline.json": {"events": timeline},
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
    (analysis_dir / "report.html").write_text(html, encoding="utf-8")

    return analysis_dir, summary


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


def main():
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


if __name__ == "__main__":
    raise SystemExit(main())
