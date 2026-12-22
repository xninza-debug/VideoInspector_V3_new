"""TVMON detached-player media observer for an already-open authorized browser tab.

Captures ordinary network metadata only. It never stores Cookie/Authorization values,
replays credentials, bypasses access controls, or decrypts DRM-protected media.
"""
from __future__ import annotations

import hashlib
import json
import re
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urljoin

from playwright.sync_api import sync_playwright
from media_status import classify_download_status, render_download_status

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
CDP = "http://127.0.0.1:9222"
MEDIA_SUFFIXES = (".m3u8", ".mpd", ".mp4", ".m4v", ".webm", ".mkv")
HLS_MIMES = {
    "application/vnd.apple.mpegurl", "application/x-mpegurl",
    "audio/mpegurl", "audio/x-mpegurl",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def host_of(url: str) -> str:
    try:
        return (urlsplit(url).hostname or "").lower()
    except Exception:
        return ""


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def wait_for_enter_with_event_pump(page) -> None:
    """Wait for Enter without starving Playwright's synchronous event loop."""
    try:
        import msvcrt
    except ImportError:
        input("Press Enter to stop and save: ")
        return
    while True:
        page.wait_for_timeout(200)  # pumps Playwright network callbacks
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key in ("\r", "\n"):
                return
            if key == "\x03":
                raise KeyboardInterrupt


def safe_header_summary(headers: dict) -> dict:
    """Keep only non-secret request context; never persist cookie/auth values."""
    lowered = {str(k).lower(): str(v) for k, v in (headers or {}).items()}
    cookie = lowered.get("cookie", "")
    cookie_names = sorted({p.split("=", 1)[0].strip() for p in cookie.split(";") if "=" in p and p.split("=", 1)[0].strip()})
    return {
        "cookie_present": bool(cookie),
        "cookie_count": len(cookie_names),
        "cookie_names": cookie_names,
        "authorization_present": bool(lowered.get("authorization")),
        "referer_present": bool(lowered.get("referer")),
        "referer": lowered.get("referer"),
        "origin_present": bool(lowered.get("origin")),
        "origin": lowered.get("origin"),
        "user_agent_present": bool(lowered.get("user-agent")),
        "user_agent": lowered.get("user-agent"),
        "accept_present": bool(lowered.get("accept")),
        "accept": lowered.get("accept"),
        "range": lowered.get("range"),
    }


def resolve_latest_detached_tab(pages, results_root: Path = RESULTS):
    """Match the latest 51 detach record to an already-open player page."""
    records = sorted(results_root.glob("tvmon_detach_*/detach_status.json"),
                     key=lambda p: p.stat().st_mtime, reverse=True) if results_root.exists() else []
    for record_path in records:
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        target = record.get("new_tab_url") or record.get("player_url")
        if not target:
            continue
        for page in pages:
            try:
                if not page.is_closed() and page.url == target:
                    return page
            except Exception:
                continue
    return None


def classify_media(url: str, mime: str) -> str | None:
    path = urlsplit(url).path.lower()
    mime = (mime or "").split(";", 1)[0].strip().lower()
    if path.endswith(".m3u8") or mime in HLS_MIMES:
        return "MEDIA_MANIFEST"
    if path.endswith(".mpd") or "dash+xml" in mime:
        return "MEDIA_MANIFEST"
    if path.endswith((".mp4", ".m4v", ".webm", ".mkv")) or mime.startswith("video/"):
        # Do not promote individual transport/fMP4 segments to whole-video candidates.
        if path.endswith((".ts", ".m4s", ".cmfv", ".cmfa")) or mime == "video/mp2t":
            return None
        return "MEDIA_FILE"
    return None



def parse_hls_key_declarations(manifest_text: str, manifest_url: str) -> list[dict]:
    """Extract HLS key declarations as metadata only; never fetch or store key bytes."""
    declarations = []
    for line in (manifest_text or "").replace("\r", "").split("\n"):
        line = line.strip()
        if not line.startswith(("#EXT-X-KEY:", "#EXT-X-SESSION-KEY:")):
            continue
        raw = line.split(":", 1)[1]
        attrs = {}
        # Commas inside quoted attribute values are not separators.
        parts, token, quoted = [], "", False
        for char in raw:
            if char == '"':
                quoted = not quoted
            if char == "," and not quoted:
                parts.append(token); token = ""
            else:
                token += char
        if token:
            parts.append(token)
        for part in parts:
            if "=" in part:
                key, value = part.split("=", 1)
                attrs[key.strip().upper()] = value.strip().strip('"')
        uri = urljoin(manifest_url, attrs["URI"]) if attrs.get("URI") else None
        declarations.append({
            "tag": line.split(":", 1)[0],
            "method": attrs.get("METHOD", "UNKNOWN").upper(),
            "keyformat": attrs.get("KEYFORMAT", "identity"),
            "key_uri": uri,
            "iv_present": bool(attrs.get("IV")),
            "key_uri_present": bool(uri),
        })
    return declarations

def make_candidate(url: str, mime: str, status: int | None, size: str | None,
                   request_headers: dict, page_url: str, page_title: str,
                   source_site: str, player_url: str) -> dict | None:
    category = classify_media(url, mime)
    if not category:
        return None
    digest = hashlib.sha1(url.encode("utf-8", "replace")).hexdigest()[:12]
    return {
        "id": f"TVMON_{digest}",
        "candidate": f"TVMON_{digest}",
        "url": url,
        "category": category,
        "status": int(status) if status is not None else "REQUEST_OBSERVED_NO_RESPONSE",
        "http": int(status) if status is not None else None,
        "mime": (mime or "").split(";", 1)[0].strip().lower(),
        "size": int(size) if str(size or "").isdigit() else None,
        "page_url": page_url,
        "page_title": page_title,
        "video_title": page_title,
        "source_site": source_site or host_of(page_url),
        "player_id": urlsplit(player_url).path.rstrip("/").split("/")[-1],
        "player_confidence": "OBSERVED_IN_DETACHED_PLAYER_TAB",
        "frame_url": player_url,
        "request_context": safe_header_summary(request_headers),
        "downloadability": ("OBSERVED_MEDIA_REQUEST" if status is not None and 200 <= int(status) < 300
                            else "REQUEST_OBSERVED_NO_RESPONSE" if status is None
                            else "HTTP_RESPONSE_NOT_SUCCESS"),
        "source_mode": "TVMON_DETACHED_TAB_ANALYZER",
    }


def main() -> int:
    RESULTS.mkdir(parents=True, exist_ok=True)
    session = RESULTS / f"analysis_tvmon_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
    raw_dir = session / "RAW"
    analysis_dir = session / "analysis"
    raw_dir.mkdir(parents=True, exist_ok=True)
    events_path = raw_dir / "player_network_events.jsonl"
    manifest = {
        "schema": "VideoInspector TVMON detached-tab analysis v1",
        "mode": "TVMON_DETACHED_PLAYER_ANALYZER",
        "status": "STARTING",
        "started_at_utc": utc_now(),
        "cdp_endpoint": CDP,
        "credential_values_saved": False,
        "credential_replay": False,
        "drm_bypass": False,
    }
    write_json(session / "session_manifest.json", manifest)

    print("=" * 68)
    print("TVMON ANALYZER (52) - DETACHED PLAYER TAB")
    print("=" * 68)
    print("Attaching to the existing Chrome Beta CDP session. Browser will not be launched.")

    try:
        with sync_playwright() as pw:
            browser = pw.chromium.connect_over_cdp(CDP)
            if not browser.contexts:
                raise RuntimeError("CDP browser context not found")
            context = browser.contexts[0]
            pages = [p for p in context.pages if not p.is_closed()]
            if not pages:
                raise RuntimeError("No open browser tabs.")

            player_page = resolve_latest_detached_tab(pages)
            if player_page is not None:
                print("\nAuto-selected the latest player tab opened by option 51:")
                print(f"{player_page.title()[:60]} | {player_page.url}")
            else:
                print("\n[OPEN TABS]")
                for index, page in enumerate(pages, 1):
                    try:
                        title = page.title()
                    except Exception:
                        title = ""
                    print(f"{index}. {title[:60]} | {page.url}")
                raw = input("Player tab number to analyze (Enter=cancel): ").strip()
                if not raw:
                    return 0
                if not raw.isdigit() or not 1 <= int(raw) <= len(pages):
                    print("Invalid tab number.")
                    return 2
                player_page = pages[int(raw) - 1]
            player_url = player_page.url
            if not player_url.startswith(("http://", "https://")):
                print("Selected tab is not an HTTP/HTTPS page.")
                return 2

            source_pages = [p for p in pages if p is not player_page and "tvmon" in host_of(p.url)]
            source_page = source_pages[-1] if source_pages else None
            source_url = source_page.url if source_page else player_url
            source_title = source_page.title() if source_page else player_page.title()
            source_site = host_of(source_url)
            events = []
            candidates_by_url = {}
            event_count = {"request": 0, "response": 0, "failed": 0, "media_response": 0,
                           "manifest": 0, "key_request": 0, "key_response": 0, "segment_request": 0}
            key_http_statuses = []
            manifest_key_declarations = {}
            key_observations = {}
            last_panel_state = None
            started_monotonic = time.monotonic()
            last_event = "WAITING_FOR_NETWORK_EVENT"
            print("\n[LIVE MONITOR] Recording is active. Counters update on every observed event.", flush=True)
            print("[LIVE] REQUEST=0 RESPONSE=0 FAILED=0 MEDIA=0 MANIFEST=0 KEY=0/0 SEGMENT=0 QUEUE=WAITING_FOR_SAVE", flush=True)

            def resource_kind(url: str, mime: str = "") -> str:
                path = urlsplit(url).path.lower()
                low = url.lower()
                if path.endswith((".m3u8", ".mpd")) or "mpegurl" in mime.lower() or "dash+xml" in mime.lower():
                    return "MANIFEST"
                if any(token in path.rsplit("/", 1)[-1] for token in ("key", "license")) or "keyformat" in low or "key_uri" in low:
                    return "KEY"
                if path.endswith((".ts", ".m4s", ".cmfv", ".cmfa", ".aac", ".mp4")):
                    return "SEGMENT"
                return "OTHER"

            def live_status(event_name: str) -> None:
                nonlocal last_panel_state
                elapsed = int(time.monotonic() - started_monotonic)
                mins, secs = divmod(elapsed, 60)
                state, reason = classify_download_status(candidates_by_url, key_http_statuses)
                key_state = (f"HTTP {key_http_statuses[-1]}" if key_http_statuses else
                             "REQUEST OBSERVED" if event_count["key_request"] else "NOT OBSERVED")
                # Show the large panel immediately when the state changes; keep compact
                # counters visible for every subsequent network event.
                panel_key = (state, reason, len(candidates_by_url), key_state)
                if panel_key != last_panel_state:
                    render_download_status(state, reason, len(candidates_by_url), key_state)
                    last_panel_state = panel_key
                print((f"[LIVE {mins:02d}:{secs:02d}] {event_name} | "
                       f"REQ={event_count['request']} RESP={event_count['response']} FAIL={event_count['failed']} "
                       f"MEDIA={len(candidates_by_url)} MANIFEST={event_count['manifest']} "
                       f"KEY={event_count['key_response']}/{event_count['key_request']} "
                       f"SEGMENT={event_count['segment_request']} STATUS={state}"), flush=True)

            def save_event(row: dict) -> None:
                nonlocal last_event
                events.append(row)
                last_event = str(row.get("type", "EVENT"))
                with events_path.open("a", encoding="utf-8") as handle:
                    handle.write(json.dumps(row, ensure_ascii=False) + "\n")
                live_status(last_event)

            def on_request(request):
                event_count["request"] += 1
                kind = resource_kind(request.url)
                if kind == "MANIFEST": event_count["manifest"] += 1
                elif kind == "KEY": event_count["key_request"] += 1
                elif kind == "SEGMENT": event_count["segment_request"] += 1
                save_event({
                    "ts_utc": utc_now(), "type": "REQUEST", "url": request.url,
                    "method": request.method, "resource_type": request.resource_type,
                    "resource_kind": kind,
                    "is_navigation": request.is_navigation_request(),
                })
                # Record a provisional candidate at REQUEST time as well as RESPONSE time.
                # Some players expose useful manifest URLs with missing/nonstandard MIME headers.
                try:
                    request_headers = request.all_headers()
                    provisional = make_candidate(
                        request.url, "", None, None, request_headers,
                        source_url, source_title, source_site, player_url,
                    )
                    if provisional:
                        existing = candidates_by_url.get(request.url, {})
                        existing.update({k: v for k, v in provisional.items() if v not in (None, "", {}, [])})
                        existing["request_observed"] = True
                        candidates_by_url[request.url] = existing
                        live_status("MEDIA_CANDIDATE_REQUEST")
                except Exception as exc:
                    save_event({"ts_utc": utc_now(), "type": "REQUEST_METADATA_ERROR",
                                "url": request.url, "error_type": type(exc).__name__})

            def on_response(response):
                event_count["response"] += 1
                try:
                    headers = response.headers
                    mime = headers.get("content-type", "")
                    length = headers.get("content-length")
                    request = response.request
                    request_headers = request.all_headers()
                    kind = resource_kind(response.url, mime)
                    key_length = None
                    if kind == "KEY":
                        try:
                            key_length = int(length) if str(length or "").isdigit() else len(response.body())
                        except Exception:
                            key_length = None
                        event_count["key_response"] += 1
                        key_http_statuses.append(int(response.status))
                    row = {
                        "ts_utc": utc_now(), "type": "RESPONSE", "url": response.url,
                        "status": response.status, "content_type": mime,
                        "content_length": length, "resource_kind": kind,
                        "key_response_length": key_length if kind == "KEY" else None,
                        "key_length_valid_raw_aes128": (key_length == 16) if kind == "KEY" and key_length is not None else None,
                        "resource_type": request.resource_type,
                    }
                    save_event(row)
                    if kind == "KEY":
                        key_observations[response.url] = {
                            "http_status": int(response.status),
                            "response_length": key_length,
                            "length_matches_raw_aes128": key_length == 16 if key_length is not None else None,
                            "key_bytes_saved": False,
                        }
                        if key_length is not None and key_length == 16:
                            print("[KEY] Response length 16 bytes; length matches raw AES-128 format only (not proof of validity).", flush=True)
                        elif key_length is not None:
                            print(f"[KEY WARNING] Response length {key_length} bytes; not a 16-byte raw AES-128 key.", flush=True)
                    if kind == "MANIFEST":
                        try:
                            body = response.body()
                            if len(body) <= 2 * 1024 * 1024:
                                declarations = parse_hls_key_declarations(body.decode("utf-8", "replace"), response.url)
                                if declarations:
                                    manifest_key_declarations[response.url] = declarations
                                    save_event({"ts_utc": utc_now(), "type": "MANIFEST_KEY_DECLARATIONS",
                                                "manifest_url": response.url,
                                                "declarations": [{k: v for k, v in row.items() if k != "key_uri"} | {"key_uri": row.get("key_uri")} for row in declarations]})
                        except Exception as manifest_exc:
                            save_event({"ts_utc": utc_now(), "type": "MANIFEST_BODY_READ_ERROR",
                                        "url": response.url, "error_type": type(manifest_exc).__name__})
                    candidate = make_candidate(
                        response.url, mime, response.status, length, request_headers,
                        source_url, source_title, source_site, player_url,
                    )
                    if candidate:
                        event_count["media_response"] += 1
                        previous = candidates_by_url.get(response.url, {})
                        previous.update(candidate)
                        previous["response_observed"] = True
                        candidates_by_url[response.url] = previous
                        live_status("MEDIA_CANDIDATE_RESPONSE")
                except Exception as exc:
                    save_event({"ts_utc": utc_now(), "type": "RESPONSE_METADATA_ERROR",
                                "url": response.url, "error_type": type(exc).__name__})

            def on_failed(request):
                event_count["failed"] += 1
                save_event({"ts_utc": utc_now(), "type": "REQUEST_FAILED",
                            "url": request.url, "failure": request.failure})

            live_status("RECORDING_STARTED")
            player_page.on("request", on_request)
            player_page.on("response", on_response)
            player_page.on("requestfailed", on_failed)
            try:
                snapshot = player_page.evaluate("""() => ({url:location.href,title:document.title,
                  videos:[...document.querySelectorAll('video')].map(v=>({
                    currentSrc:v.currentSrc||v.src||null, blob:(v.currentSrc||v.src||'').startsWith('blob:'),
                    paused:v.paused,currentTime:v.currentTime,duration:Number.isFinite(v.duration)?v.duration:null,
                    readyState:v.readyState,videoWidth:v.videoWidth,videoHeight:v.videoHeight})),
                  playerLibraries:['DPlayer','Hls','jwplayer','videojs','shaka'].filter(k=>!!window[k])})""")
            except Exception as exc:
                snapshot = {"snapshot_error": f"{type(exc).__name__}: {exc}"}
            write_json(raw_dir / "player_snapshot_start.json", snapshot)

            print("\n[ANALYSIS READY]")
            print("Network listeners are armed on the selected detached player tab.")
            print("Start playback if needed. Live counters above show whether events are arriving.")
            print("Press Enter to stop recording and save candidates; Ctrl+C also stops safely.")
            print("Only requests from the selected detached player tab are observed.")
            wait_for_enter_with_event_pump(player_page)
            try:
                final_snapshot = player_page.evaluate("""() => ({url:location.href,title:document.title,
                  videos:[...document.querySelectorAll('video')].map(v=>({
                    currentSrc:v.currentSrc||v.src||null,blob:(v.currentSrc||v.src||'').startsWith('blob:'),
                    paused:v.paused,currentTime:v.currentTime,duration:Number.isFinite(v.duration)?v.duration:null,
                    readyState:v.readyState,videoWidth:v.videoWidth,videoHeight:v.videoHeight}))})""")
            except Exception as exc:
                final_snapshot = {"snapshot_error": f"{type(exc).__name__}: {exc}"}
            write_json(raw_dir / "player_snapshot_end.json", final_snapshot)
            player_page.remove_listener("request", on_request)
            player_page.remove_listener("response", on_response)
            player_page.remove_listener("requestfailed", on_failed)

            # Relate manifest-declared KEY URIs to browser-observed KEY responses.
            for manifest_url, declarations in manifest_key_declarations.items():
                manifest_candidate = candidates_by_url.get(manifest_url)
                if manifest_candidate is not None:
                    manifest_candidate["hls_key_declarations"] = [
                        {**row, "browser_observation": key_observations.get(row.get("key_uri"))}
                        for row in declarations
                    ]
            candidates = sorted(candidates_by_url.values(), key=lambda x: (x.get("category") != "MEDIA_MANIFEST", -int(x.get("size") or 0)))
            write_json(analysis_dir / "media_analysis.json", {
                "schema": "VideoInspector V3 media analysis compatible v43",
                "analysis_mode": "TVMON_DETACHED_PLAYER_ANALYZER",
                "source": {"site": source_site, "page_url": source_url, "page_title": source_title},
                "player": {"url": player_url, "title": player_page.title()},
                "summary": {"event_count": len(events), **event_count,
                            "candidate_count": len(candidates),
                            "manifest_key_declaration_count": sum(len(x) for x in manifest_key_declarations.values()),
                            "key_http_statuses": key_http_statuses},
                "key_observations": key_observations,
                "candidates": candidates,
            })
            manifest.update({
                "status": "COMPLETED" if candidates else "COMPLETED_NO_MEDIA_CANDIDATES",
                "ended_at_utc": utc_now(), "source_url": source_url,
                "player_url": player_url, "player_title": player_page.title(),
                "event_count": len(events), **event_count,
                "candidate_count": len(candidates),
                "manifest_key_declaration_count": sum(len(x) for x in manifest_key_declarations.values()),
                "key_http_statuses": key_http_statuses,
                "analysis_file": "analysis/media_analysis.json",
                "raw_events_file": "RAW/player_network_events.jsonl",
            })
            write_json(session / "session_manifest.json", manifest)
            print("\n[ANALYSIS RESULT]")
            print(f"Requests {event_count['request']} | Responses {event_count['response']} | Failed {event_count['failed']}")
            print(f"Media response candidates {event_count['media_response']} | download candidates {len(candidates)}")
            print(f"Manifest requests {event_count['manifest']} | KEY requests/responses {event_count['key_request']}/{event_count['key_response']} | Segment requests {event_count['segment_request']}")
            print(f"Last event: {last_event} | Elapsed: {int(time.monotonic()-started_monotonic)} sec | Recording: STOPPED")
            final_state, final_reason = classify_download_status(candidates_by_url, key_http_statuses)
            render_download_status(final_state, final_reason, len(candidates),
                                   f"HTTP {key_http_statuses[-1]}" if key_http_statuses else "NOT OBSERVED",
                                   "REGISTERED IN SESSION; SELECT VIA OPTION 6" if candidates else "NO CANDIDATE")
            print("Download queue: candidates are saved in this session; select them with option 6 (not auto-enqueued).")
            if any(code in (401, 403) for code in key_http_statuses):
                denied = next(code for code in reversed(key_http_statuses) if code in (401, 403))
                print(f"[DOWNLOAD BLOCKED] HLS KEY endpoint returned HTTP {denied} in the browser trace.")
                print("[DOWNLOAD BLOCKED] V3 will not bypass this denial or substitute another key source.")
                print("[NEXT CHECK] Compare manifest KEY URI, browser KEY response status/length, and option 6 download_result.json.")
            for i, item in enumerate(candidates, 1):
                print(f"{i}. {item['category']} | HTTP {item['http']} | {item['mime']} | {item['url'][:150]}")
            print(f"Result folder: {session}")
            if not candidates:
                print("No download candidates. Observed evidence was saved; no DRM or access-control bypass was attempted.")
            else:
                print("Use option 6 to select candidates from this session.")
            return 0
    except KeyboardInterrupt:
        manifest.update({"status": "CANCELLED", "ended_at_utc": utc_now()})
        write_json(session / "session_manifest.json", manifest)
        print("\nCancelled by user. Saved RAW data is preserved.")
        return 130
    except Exception as exc:
        manifest.update({"status": "ERROR", "ended_at_utc": utc_now(),
                         "error_type": type(exc).__name__, "error": str(exc)[:1000]})
        write_json(session / "session_manifest.json", manifest)
        print(f"Analysis error: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
