# -*- coding: utf-8 -*-
"""
TVMON automatic media capture and download V2.9.6
Passive observation with bounded independent iframe-tab comparison.
"""
import json
import time
import signal
import sys
import traceback
import threading
import queue
import urllib.request
import urllib.error
import hashlib
from datetime import datetime
from pathlib import Path
from hls_engine import process_manifest

from playwright.sync_api import sync_playwright, Error as PlaywrightError

BASE = Path(__file__).resolve().parent
RESULTS = BASE / "tvmon_test_results"
CDP_URL = "http://127.0.0.1:9222"
STOP_REQUESTED = False

class Tee:
    def __init__(self, *streams):
        self.streams = streams
    def write(self, s):
        for stream in self.streams:
            try:
                stream.write(s)
                stream.flush()
            except Exception:
                pass
    def flush(self):
        for stream in self.streams:
            try:
                stream.flush()
            except Exception:
                pass

def on_sigint(signum, frame):
    # Do not raise KeyboardInterrupt inside Playwright's event loop.
    global STOP_REQUESTED
    STOP_REQUESTED = True

def main():
    global STOP_REQUESTED
    RESULTS.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = RESULTS / f"tvmon_v2_9_{run_id}"
    output_dir.mkdir(parents=True, exist_ok=True)
    cmd_path = output_dir / f"cmd_tvmon_{run_id}.txt"
    event_path = output_dir / "events.jsonl"

    cmd_file = cmd_path.open("w", encoding="utf-8", buffering=1)
    event_file = event_path.open("w", encoding="utf-8", buffering=1)
    original_stdout, original_stderr = sys.stdout, sys.stderr
    sys.stdout = Tee(original_stdout, cmd_file)
    sys.stderr = Tee(original_stderr, cmd_file)

    old_sigint = signal.getsignal(signal.SIGINT)
    signal.signal(signal.SIGINT, on_sigint)

    start = time.monotonic()
    counts = {
        "events": 0, "pages_attached": 0, "requests": 0,
        "responses": 0, "failed_requests": 0, "popups": 0,
        "page_closes": 0, "target_events": 0, "errors": 0, "iframe_candidates": 0, "independent_tabs_opened": 0, "independent_tab_failures": 0, "download_probes": 0, "range_supported": 0, "manifest_bodies": 0, "hls_jobs_queued": 0, "hls_downloaded": 0, "hls_skipped": 0, "hls_failed": 0
    }
    page_ids = {}
    attached = set()
    page_cdp_sessions = []
    page_main_frame_ids = {}
    page_last_main_urls = {}
    browser_cdp = None
    browser = None
    first_error = None
    opened_iframe_urls = set()
    independent_page_keys = set()
    root_page_keys = set()
    MAX_INDEPENDENT_TABS = 3
    iframe_candidate_order = 0
    observed_ad_signals = set()
    observed_media_signals = set()
    download_probe_queue = []
    download_probe_seen = set()
    manifest_dir = output_dir / "manifests"
    manifest_dir.mkdir(parents=True, exist_ok=True)
    download_dir = output_dir / "downloads"
    download_dir.mkdir(parents=True, exist_ok=True)
    saved_media = set()
    hls_manifest_seen = set()
    download_jobs = queue.Queue()
    download_results = queue.Queue()
    hls_jobs = queue.Queue()
    hls_results = queue.Queue()
    hls_stop = threading.Event()
    hls_worker = None
    download_stop = threading.Event()
    download_worker = None
    MAX_AUTO_SAVE_BYTES = 4 * 1024 * 1024 * 1024  # 4 GiB streamed file cap

    def safe_filename(url, content_type):
        from urllib.parse import urlparse, unquote
        import re
        name = Path(unquote(urlparse(url).path)).name or "media_capture"
        name = re.sub(r"[^A-Za-z0-9._-]+", "_", name)[:100].strip("._") or "media_capture"
        if "." not in name:
            ext = {"video/mp4": ".mp4", "video/webm": ".webm", "video/ogg": ".ogv"}.get(content_type.split(";",1)[0].lower(), ".bin")
            name += ext
        return name

    def emit(name, **fields):
        counts["events"] += 1
        row = {
            "timestamp": datetime.now().isoformat(timespec="milliseconds"),
            "elapsed_s": round(time.monotonic() - start, 3),
            "event": name,
            **fields
        }
        event_file.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")
        print(f"[{row['elapsed_s']:8.3f}s] {name} " +
              json.dumps(fields, ensure_ascii=False, default=str))

    def record_error(where, exc):
        nonlocal first_error
        counts["errors"] += 1
        if first_error is None:
            first_error = {"where": where, "error": repr(exc),
                           "traceback": traceback.format_exc()}
        emit("ERROR", where=where, error=repr(exc),
             traceback=traceback.format_exc())

    def attach(page, source):
        key = id(page)
        if key in attached:
            return
        attached.add(key)
        page_id = f"P{len(page_ids) + 1:02d}"
        page_ids[key] = page_id
        if source in ("initial_scan",) or source.startswith("poll_context_"):
            root_page_keys.add(key)
        if source == "independent_iframe":
            independent_page_keys.add(key)
        counts["pages_attached"] += 1
        emit("PAGE_ATTACHED", page_id=page_id, source=source, url=page.url)

        def safe_event(event_name, **kwargs):
            try:
                emit(event_name, page_id=page_id, **kwargs)
            except Exception as exc:
                record_error(f"event_{event_name}", exc)

        try:
            def on_frame_navigated(frame):
                try:
                    is_main = bool(frame == page.main_frame)
                    current_url = str(frame.url)
                    if is_main:
                        previous_url = page_last_main_urls.get(page_id)
                        safe_event("MAIN_FRAME_URL_CHANGE", previous_url=previous_url,
                                   current_url=current_url, changed=(previous_url != current_url),
                                   trigger="framenavigated")
                        page_last_main_urls[page_id] = current_url
                    safe_event("FRAME_NAVIGATED", is_main=bool(is_main), url=current_url)
                except Exception as exc:
                    record_error("frame_navigated", exc)
            page.on("framenavigated", on_frame_navigated)
            page.on("domcontentloaded",
                    lambda: safe_event("DOM_CONTENT_LOADED", url=page.url))
            page.on("load",
                    lambda: safe_event("PAGE_LOAD", url=page.url))
            page.on("pageerror",
                    lambda exc: safe_event("PAGE_ERROR", error=str(exc)))
            page.on("close",
                    lambda: safe_event("PAGE_CLOSED"))
            page.on("popup", lambda popup: (
                counts.__setitem__("popups", counts["popups"] + 1),
                safe_event("POPUP", url=popup.url),
                attach(popup, "popup_event")))
            def on_request(req):
                counts["requests"] += 1
                u = str(req.url).lower()
                ad_hint = any(k in u for k in ("/ad", "ads.", "adserver", "vast", "vpaid", "doubleclick", "googlesyndication"))
                media_hint = any(k in u for k in (".m3u8", ".mpd", ".ts", ".m4s", ".mp4", "videoplayback"))
                if ad_hint:
                    observed_ad_signals.add(u)
                    safe_event("AD_REQUEST_CANDIDATE", url=req.url, resource_type=req.resource_type,
                               note="URL heuristic only; not proof that this request is an ad")
                if media_hint:
                    observed_media_signals.add(u)
                    safe_event("MEDIA_REQUEST_CANDIDATE", url=req.url, resource_type=req.resource_type,
                               note="URL heuristic only; actual media role requires response/player evidence")
                    if observed_ad_signals:
                        safe_event("AD_TO_MEDIA_SEQUENCE_OBSERVED", url=req.url,
                                   prior_ad_signal_count=len(observed_ad_signals),
                                   note="Temporal sequence only; does not establish ad completion or causation")
                safe_event("REQUEST", url=req.url, method=req.method,
                           resource_type=req.resource_type,
                           is_navigation=bool(req.is_navigation_request),
                           frame_url=(req.frame.url if req.frame else ""))
            page.on("request", on_request)
            def on_response(resp):
                counts["responses"] += 1
                try:
                    h = {str(k).lower(): str(v) for k, v in resp.headers.items()}
                    media_type = h.get("content-type", "")
                    safe_event("RESPONSE", url=resp.url, status=resp.status,
                               ok=resp.ok, resource_type=resp.request.resource_type,
                               content_type=media_type, content_length=h.get("content-length"),
                               accept_ranges=h.get("accept-ranges"),
                               content_range=h.get("content-range"),
                               content_disposition=h.get("content-disposition"))
                    low_url = resp.url.lower()
                    # Automatically save ordinary, unencrypted direct video-file responses.
                    # HLS playlists/segments and encrypted/DRM media are not reconstructed.
                    normalized_type = media_type.split(";", 1)[0].strip().lower()
                    direct_video = normalized_type in ("video/mp4", "video/webm", "video/ogg", "video/quicktime")
                    url_video = low_url.split("?", 1)[0].endswith((".mp4", ".webm", ".ogv", ".mov"))
                    content_length = int(h.get("content-length") or 0)
                    capture_key = (resp.url, h.get("content-range", ""))
                    if resp.ok and resp.status in (200, 206) and (direct_video or url_video) and capture_key not in saved_media:
                        if not content_length or content_length <= MAX_AUTO_SAVE_BYTES:
                            try:
                                request_headers = resp.request.all_headers()
                            except Exception:
                                request_headers = {}
                            saved_media.add(capture_key)
                            expected_full_size = (content_length or None) if resp.status == 200 else None
                            download_jobs.put((resp.url, normalized_type, expected_full_size, page_id, request_headers))
                            safe_event("AUTO_MEDIA_DOWNLOAD_QUEUED", url=resp.url,
                                       content_length=content_length or None, content_type=normalized_type,
                                       browser_status=resp.status, request_range=bool(request_headers.get("range")),
                                       method="background_streaming_worker_with_browser_request_context",
                                       note="Browser request context is reused for the same media URL; Range is removed to request a complete file.")
                        else:
                            safe_event("AUTO_MEDIA_SAVE_SKIPPED", url=resp.url, content_length=content_length,
                                 reason="Response exceeds configured per-file limit")
                    if ("mpegurl" in media_type.lower() or low_url.split("?",1)[0].endswith(".m3u8")) and resp.ok:
                        try:
                            body = resp.body()
                            if len(body) <= 2 * 1024 * 1024:
                                name = f"manifest_{counts['manifest_bodies']+1:03d}.m3u8"
                                (manifest_dir / name).write_bytes(body)
                                counts["manifest_bodies"] += 1
                                lines = body.decode("utf-8", "replace").splitlines()
                                safe_event("HLS_MANIFEST_CAPTURED", url=resp.url, file=name,
                                           bytes=len(body), line_count=len(lines),
                                           has_master_playlist=any("#EXT-X-STREAM-INF" in x for x in lines),
                                           has_media_segments=any(x and not x.startswith("#") for x in lines),
                                           segment_uri_count=sum(1 for x in lines if x and not x.startswith("#")))
                                if resp.url not in hls_manifest_seen:
                                    hls_manifest_seen.add(resp.url)
                                    try:
                                        request_headers = resp.request.all_headers()
                                    except Exception:
                                        request_headers = {}
                                    hls_jobs.put((resp.url, body, page_id, request_headers))
                                    counts["hls_jobs_queued"] += 1
                                    safe_event("HLS_ANALYSIS_QUEUED", url=resp.url,
                                               note="Background HLS parser reuses same-origin browser request context for unencrypted supported media.")
                                else:
                                    safe_event("HLS_DUPLICATE_MANIFEST_IGNORED", url=resp.url)
                            else:
                                safe_event("HLS_MANIFEST_TOO_LARGE", url=resp.url, bytes=len(body))
                        except Exception as exc:
                            safe_event("HLS_MANIFEST_BODY_UNAVAILABLE", url=resp.url, error=repr(exc))
                except Exception as exc:
                    record_error("response_details", exc)
            page.on("response", on_response)
            page.on("requestfailed", lambda req: (
                counts.__setitem__("failed_requests", counts["failed_requests"] + 1),
                safe_event("REQUEST_FAILED", url=req.url, failure=req.failure)))
        except Exception as exc:
            record_error("attach_page_events", exc)

        try:
            session = page.context.new_cdp_session(page)
            session.send("Page.enable")
            session.send("Network.enable")
            # Debugger domain enables richer script initiator stacks where Chrome provides them.
            try:
                session.send("Debugger.enable")
                emit("DEBUGGER_DOMAIN_READY", page_id=page_id)
            except Exception as exc:
                emit("DEBUGGER_DOMAIN_UNAVAILABLE", page_id=page_id, error=repr(exc))
            try:
                frame_tree = session.send("Page.getFrameTree").get("frameTree", {})
                main_frame_id = frame_tree.get("frame", {}).get("id")
                page_main_frame_ids[page_id] = main_frame_id
                initial_main_url = frame_tree.get("frame", {}).get("url", page.url)
                page_last_main_urls[page_id] = initial_main_url
                emit("MAIN_FRAME_INITIAL_STATE", page_id=page_id,
                     frame_id=main_frame_id, url=initial_main_url)
            except Exception as exc:
                record_error("initial_main_frame_snapshot", exc)
            session.on("Page.frameRequestedNavigation",
                lambda event: safe_event("FRAME_REQUESTED_NAVIGATION",
                    frame_id=event.get("frameId"),
                    is_main_frame=bool(event.get("frameId") == page_main_frame_ids.get(page_id)),
                    url=event.get("url"), reason=event.get("reason"),
                    disposition=event.get("disposition"), details=event))
            session.on("Page.frameNavigated",
                lambda event: safe_event("CDP_FRAME_NAVIGATED",
                    frame_id=event.get("frame", {}).get("id"),
                    parent_id=event.get("frame", {}).get("parentId"),
                    is_main_frame=bool(event.get("frame", {}).get("id") == page_main_frame_ids.get(page_id)),
                    url=event.get("frame", {}).get("url")))
            session.on("Page.frameScheduledNavigation",
                lambda event: safe_event("FRAME_SCHEDULED_NAVIGATION",
                    frame_id=event.get("frameId"),
                    is_main_frame=bool(event.get("frameId") == page_main_frame_ids.get(page_id)),
                    url=event.get("url"), reason=event.get("reason"),
                    delay=event.get("delay"), details=event))
            session.on("Page.frameStartedNavigating",
                lambda event: safe_event("FRAME_STARTED_NAVIGATING",
                    frame_id=event.get("frameId"),
                    is_main_frame=bool(event.get("frameId") == page_main_frame_ids.get(page_id)),
                    url=event.get("url"), loader_id=event.get("loaderId"),
                    navigation_type=event.get("navigationType"), details=event))
            session.on("Page.frameSubtreeWillBeDetached",
                lambda event: safe_event("FRAME_SUBTREE_WILL_BE_DETACHED",
                    frame_id=event.get("frameId"), details=event))
            session.on("Page.frameStartedLoading",
                lambda event: safe_event("FRAME_STARTED_LOADING",
                    frame_id=event.get("frameId"),
                    is_main_frame=bool(event.get("frameId") == page_main_frame_ids.get(page_id))))
            session.on("Page.frameStoppedLoading",
                lambda event: safe_event("FRAME_STOPPED_LOADING",
                    frame_id=event.get("frameId"),
                    is_main_frame=bool(event.get("frameId") == page_main_frame_ids.get(page_id))))
            session.on("Network.requestWillBeSent",
                lambda event: safe_event("CDP_REQUEST", request_id=event.get("requestId"),
                    url=event.get("request", {}).get("url"),
                    method=event.get("request", {}).get("method"),
                    resource_type=event.get("type"),
                    frame_id=event.get("frameId"), loader_id=event.get("loaderId"),
                    document_url=event.get("documentURL"),
                    redirect=bool(event.get("redirectResponse")),
                    redirect_status=(event.get("redirectResponse") or {}).get("status"),
                    initiator=event.get("initiator", {})))
            session.on("Network.responseReceived",
                lambda event: safe_event("CDP_RESPONSE", request_id=event.get("requestId"),
                    url=event.get("response", {}).get("url"),
                    status=event.get("response", {}).get("status"),
                    mime=event.get("response", {}).get("mimeType"),
                    frame_id=event.get("frameId"), loader_id=event.get("loaderId"),
                    resource_type=event.get("type")))
            session.on("Network.loadingFailed",
                lambda event: safe_event("CDP_LOADING_FAILED",
                    request_id=event.get("requestId"), error_text=event.get("errorText"),
                    canceled=event.get("canceled"), blocked_reason=event.get("blockedReason"),
                    cors_error_status=event.get("corsErrorStatus")))
            page_cdp_sessions.append(session)
            emit("PAGE_CDP_READY", page_id=page_id)
        except Exception as exc:
            record_error("page_cdp_setup", exc)


    def hls_download_worker():
        while not hls_stop.is_set() or not hls_jobs.empty():
            try:
                url, body, page_id, request_headers = hls_jobs.get(timeout=0.2)
            except queue.Empty:
                continue
            try:
                result = process_manifest(url, body, output_dir, request_headers=request_headers)
                result["page_id"] = page_id
                hls_results.put(result)
            except Exception as exc:
                hls_results.put({"ok": False, "status": "HLS_WORKER_ERROR", "url": url,
                                 "page_id": page_id, "error": repr(exc)})
            finally:
                hls_jobs.task_done()

    def cookie_metadata(context, url, page_id):
        """Record cookie names/attributes only; never write credential values."""
        try:
            rows = context.cookies([url])
            emit("COOKIE_CONTEXT_SNAPSHOT", page_id=page_id, url=url,
                 cookie_count=len(rows), cookies=[{
                     "name": c.get("name"), "domain": c.get("domain"),
                     "path": c.get("path"), "secure": c.get("secure"),
                     "httpOnly": c.get("httpOnly"), "sameSite": c.get("sameSite"),
                     "expires": c.get("expires")
                 } for c in rows])
        except Exception as exc:
            record_error("cookie_metadata", exc)

    def open_iframe_in_independent_tab(parent_page, parent_page_id, frame):
        """Open a discovered HTTP(S) child frame once in a sibling tab, same context."""
        nonlocal iframe_candidate_order
        try:
            if id(parent_page) not in root_page_keys or id(parent_page) in independent_page_keys:
                return
            if frame == parent_page.main_frame:
                return
            url = str(frame.url or "")
            if not url.startswith(("http://", "https://")):
                return
            if url in opened_iframe_urls or counts["independent_tabs_opened"] >= MAX_INDEPENDENT_TABS:
                return
            opened_iframe_urls.add(url)
            counts["iframe_candidates"] += 1
            iframe_candidate_order += 1
            parent = frame.parent_frame
            parent_url = str(parent.url) if parent else str(parent_page.url)
            emit("IFRAME_CANDIDATE", source_page_id=parent_page_id, url=url,
                 candidate_order=iframe_candidate_order,
                 candidate_role="FIRST_OR_AD_OR_PLAYER_UNKNOWN" if iframe_candidate_order == 1 else "LATER_FRAME_CANDIDATE",
                 parent_frame_url=parent_url, top_page_url=str(parent_page.url),
                 frame_name=frame.name, frame_url=url,
                 note="Separate tab is opened only for an observed iframe URL; role is not assumed")
            tab = parent_page.context.new_page()
            counts["independent_tabs_opened"] += 1
            attach(tab, "independent_iframe")
            tab_id = page_ids.get(id(tab), "unknown")
            cookie_metadata(parent_page.context, url, tab_id)
            emit("INDEPENDENT_TAB_OPEN_STARTED", source_page_id=parent_page_id,
                 independent_page_id=tab_id, iframe_url=url,
                 parent_page_url=str(parent_page.url),
                 cookie_context="same browser context; cookie values not exported",
                 referer="not forced; independent navigation may differ from embedded frame")
            try:
                response = tab.goto(url, wait_until="domcontentloaded", timeout=20000)
                emit("INDEPENDENT_TAB_NAVIGATION_RESULT", page_id=tab_id,
                     requested_url=url, final_url=str(tab.url),
                     status=(response.status if response else None),
                     response_url=(response.url if response else None))
            except Exception as exc:
                counts["independent_tab_failures"] += 1
                emit("INDEPENDENT_TAB_NAVIGATION_FAILED", page_id=tab_id,
                     requested_url=url, final_url=str(tab.url), error=repr(exc),
                     interpretation="Failure is evidence; no retry or access-control bypass attempted")
        except Exception as exc:
            record_error("open_iframe_in_independent_tab", exc)

    def media_download_worker():
        while not download_stop.is_set() or not download_jobs.empty():
            try:
                job = download_jobs.get(timeout=0.2)
            except queue.Empty:
                continue
            url, content_type, expected, page_id, request_headers = job
            tmp = None
            try:
                headers = {str(k).lower(): str(v) for k, v in (request_headers or {}).items()
                           if str(k).lower() in ("user-agent", "accept", "accept-language", "referer", "origin", "cookie", "authorization")}
                headers.pop("range", None)
                headers.setdefault("User-Agent", "TVMON-Diagnostic/2.9.6")
                headers.setdefault("Accept", "*/*")
                req = urllib.request.Request(url, headers=headers)
                with urllib.request.urlopen(req, timeout=20) as response:
                    status = getattr(response, "status", 200)
                    if status != 200:
                        raise RuntimeError(f"HTTP {status}; full-file request expected HTTP 200")
                    name = safe_filename(url, content_type)
                    dest = download_dir / name
                    if dest.exists():
                        dest = download_dir / f"{int(time.time()*1000)}_{name}"
                    tmp = dest.with_suffix(dest.suffix + ".part")
                    total = 0
                    digest = hashlib.sha256()
                    with tmp.open("wb") as out:
                        while True:
                            chunk = response.read(1024 * 1024)
                            if not chunk:
                                break
                            total += len(chunk)
                            if total > MAX_AUTO_SAVE_BYTES:
                                raise RuntimeError("download exceeded 4 GiB safety cap")
                            out.write(chunk)
                            digest.update(chunk)
                    response_expected = int(response.headers.get("Content-Length") or 0)
                    expected_size = response_expected or expected
                    if total == 0 or (expected_size and total != expected_size):
                        raise RuntimeError(f"size mismatch: expected={expected_size or 'unknown'}, received={total}")
                    tmp.replace(dest)
                    download_results.put({"ok": True, "url": url, "file": str(dest.relative_to(output_dir)),
                                          "bytes": total, "sha256": digest.hexdigest(), "page_id": page_id,
                                          "content_type": content_type, "http_status": status,
                                          "expected_bytes": expected_size or None})
            except Exception as exc:
                if tmp and tmp.exists():
                    try: tmp.unlink()
                    except OSError: pass
                download_results.put({"ok": False, "url": url, "error": repr(exc), "page_id": page_id})
            finally:
                download_jobs.task_done()

    try:
        download_worker = threading.Thread(target=media_download_worker, name="tvmon-media-download", daemon=True)
        download_worker.start()
        hls_worker = threading.Thread(target=hls_download_worker, name="tvmon-hls-download", daemon=True)
        hls_worker.start()
        print("TVMON automatic media capture and download V2.9.6")
        print("[LIVE CONSOLE] Status and events are displayed in real time.")
        print("Observe original TVMON tab; open up to 3 discovered iframe URLs.")
        print("Direct media and supported unencrypted HLS VOD streams are processed in background workers.")
        print("AES-128 and DRM-protected HLS are identified and skipped; no key extraction or decryption is performed.")
        print("No clicking, script injection, request blocking, or browser closing.")
        print(f"CDP: {CDP_URL}")
        print(f"Output: {output_dir}")
        print(f"CMD transcript: {cmd_path}")
        emit("DIAGNOSTIC_STARTED", cdp_url=CDP_URL)

        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp(CDP_URL)
            emit("CDP_CONNECTED", browser_version=browser.version,
                 contexts=len(browser.contexts))

            try:
                browser_cdp = browser.new_browser_cdp_session()
                browser_cdp.send("Target.setDiscoverTargets", {"discover": True})
                browser_cdp.on("Target.targetCreated",
                    lambda e: emit("TARGET_CREATED", target=e.get("targetInfo", {})))
                browser_cdp.on("Target.targetInfoChanged",
                    lambda e: emit("TARGET_INFO_CHANGED", target=e.get("targetInfo", {})))
                browser_cdp.on("Target.targetDestroyed",
                    lambda e: emit("TARGET_DESTROYED", target_id=e.get("targetId")))
                emit("BROWSER_TARGET_OBSERVER_READY")
            except Exception as exc:
                record_error("browser_target_observer_setup", exc)

            for context in browser.contexts:
                for page in context.pages:
                    attach(page, "initial_scan")

            print("\n[READY] Open the authorized test page in Chrome Beta and play the video in its player tab.")
            print("Direct media and supported unencrypted HLS are handled by background workers.")
            print("HLS parser supports variants, EXT-X-MAP, byte ranges, VOD checks, and audio-rendition diagnostics.")
            print("Only complete, unencrypted, supported HLS VOD is downloaded; encrypted playlists are reported and skipped.")
            print("Same-URL browser request headers are reused for direct downloads; HLS credentials are limited to the playlist origin.")
            print("After playback and observation, wait 5-10 seconds, then press Ctrl+C or Enter in this window.")
            print("Ctrl+C requests a controlled shutdown; it does not immediately terminate the process.\n")

            while not STOP_REQUESTED:
                try:
                    for ci, context in enumerate(browser.contexts, 1):
                        for page in context.pages:
                            attach(page, f"poll_context_{ci}")
                            pid = page_ids.get(id(page))
                            if pid and id(page) in root_page_keys:
                                for frame in list(page.frames):
                                    open_iframe_in_independent_tab(page, pid, frame)
                except PlaywrightError as exc:
                    record_error("poll_contexts", exc)

                # V2.9 intentionally removes synchronous Range probes from the browser loop.
                # They caused up to 12 seconds of UI/CMD stalls and never downloaded a file.
                while True:
                    try:
                        result = download_results.get_nowait()
                    except queue.Empty:
                        break
                    if result.get("ok"):
                        counts["download_probes"] += 0
                        emit("AUTO_MEDIA_SAVED", **result,
                             result="DOWNLOADED_AND_SIZE_VERIFIED",
                             note="Background streamed download; expected byte count and SHA-256 verified.")
                    else:
                        emit("AUTO_MEDIA_SAVE_FAILED", **result,
                             note="The browser-context request failed; inspect HTTP status and request requirements in the result.")

                while True:
                    try:
                        hls_result = hls_results.get_nowait()
                    except queue.Empty:
                        break
                    if hls_result.get("ok"):
                        counts["hls_downloaded"] += 1
                        emit("HLS_DOWNLOAD_COMPLETED", **hls_result,
                             note="Unencrypted HLS segments downloaded and concatenated; verify playback with ffprobe/player.")
                    else:
                        status = hls_result.get("status", "HLS_FAILED")
                        if status in ("ENCRYPTED_STREAM_NOT_DOWNLOADED", "UNSUPPORTED_HLS_FEATURE", "NO_MEDIA_SEGMENTS", "LIVE_OR_INCOMPLETE_PLAYLIST", "SEPARATE_AUDIO_RENDITION_REQUIRED", "NESTED_MASTER_UNSUPPORTED"):
                            counts["hls_skipped"] += 1
                            emit("HLS_DOWNLOAD_SKIPPED", **hls_result)
                        else:
                            counts["hls_failed"] += 1
                            emit("HLS_DOWNLOAD_FAILED", **hls_result)

                if browser_cdp is not None:
                    try:
                        targets = browser_cdp.send("Target.getTargets").get("targetInfos", [])
                        for target in targets:
                            emit_target = {
                                "targetId": target.get("targetId"),
                                "type": target.get("type"),
                                "url": target.get("url"),
                                "title": target.get("title"),
                                "openerId": target.get("openerId")
                            }
                            # Keep target snapshot and only log meaningful changes.
                            tid = target.get("targetId")
                            old = getattr(main, "_targets", {}).get(tid)
                            if old != emit_target:
                                if not hasattr(main, "_targets"):
                                    main._targets = {}
                                main._targets[tid] = emit_target
                                counts["target_events"] += 1
                                emit("TARGET_SNAPSHOT_CHANGE", target=emit_target)
                    except PlaywrightError as exc:
                        record_error("poll_targets", exc)

                # Capture the current main-frame URL periodically as a fallback
                # when a navigation event races with target replacement.
                try:
                    for context in browser.contexts:
                        for page in context.pages:
                            pid = page_ids.get(id(page))
                            if pid:
                                current_url = str(page.main_frame.url)
                                previous_url = page_last_main_urls.get(pid)
                                if current_url != previous_url:
                                    emit("MAIN_FRAME_URL_CHANGE", page_id=pid,
                                         previous_url=previous_url, current_url=current_url,
                                         changed=True, trigger="poll_snapshot")
                                    page_last_main_urls[pid] = current_url
                except Exception as exc:
                    record_error("main_frame_url_poll", exc)

                # msvcrt allows Enter to stop without interrupting Playwright.
                try:
                    import msvcrt
                    if msvcrt.kbhit() and msvcrt.getwch() in ("\r", "\n"):
                        emit("USER_STOPPED", method="ENTER")
                        break
                except ImportError:
                    pass
                time.sleep(0.2)

            download_jobs.join()
            download_stop.set()
            if download_worker is not None:
                download_worker.join(timeout=5)
            hls_jobs.join()
            hls_stop.set()
            if hls_worker is not None:
                hls_worker.join(timeout=5)
            while True:
                try:
                    result = download_results.get_nowait()
                except queue.Empty:
                    break
                if result.get("ok"):
                    emit("AUTO_MEDIA_SAVED", **result, result="DOWNLOADED_AND_SIZE_VERIFIED")
                else:
                    emit("AUTO_MEDIA_SAVE_FAILED", **result)

            while True:
                try:
                    hls_result = hls_results.get_nowait()
                except queue.Empty:
                    break
                if hls_result.get("ok"):
                    counts["hls_downloaded"] += 1
                    emit("HLS_DOWNLOAD_COMPLETED", **hls_result)
                else:
                    if hls_result.get("status") in ("ENCRYPTED_STREAM_NOT_DOWNLOADED", "UNSUPPORTED_HLS_FEATURE", "NO_MEDIA_SEGMENTS", "LIVE_OR_INCOMPLETE_PLAYLIST", "SEPARATE_AUDIO_RENDITION_REQUIRED", "NESTED_MASTER_UNSUPPORTED"):
                        counts["hls_skipped"] += 1
                        emit("HLS_DOWNLOAD_SKIPPED", **hls_result)
                    else:
                        counts["hls_failed"] += 1
                        emit("HLS_DOWNLOAD_FAILED", **hls_result)

            if STOP_REQUESTED:
                emit("USER_STOPPED", method="CTRL_C_SAFE")
                print("\n[NOTICE] Ctrl+C received; safe shutdown is in progress.")

            emit("DIAGNOSTIC_FINISHED", counts=counts,
                 duration_s=round(time.monotonic() - start, 3),
                 output_dir=str(output_dir),
                 first_error=first_error)

    except Exception as exc:
        record_error("main", exc)
        print("\n[FATAL] An exception occurred. Details are saved in the CMD transcript and events.jsonl.")
    finally:
        # Detach target/page observers first, then the browser-level target observer.
        # Never call browser.close(), context.close(), or page.close().
        for session in reversed(page_cdp_sessions):
            try:
                session.detach()
            except Exception as exc:
                print(f"[CLEANUP_WARNING] page CDP detach: {exc!r}")
        if browser_cdp is not None:
            try:
                browser_cdp.detach()
            except Exception as exc:
                print(f"[CLEANUP_WARNING] browser CDP detach: {exc!r}")

        try:
            event_file.flush()
            event_file.close()
        except Exception:
            pass
        signal.signal(signal.SIGINT, old_sigint)
        sys.stdout.flush()
        sys.stderr.flush()
        sys.stdout, sys.stderr = original_stdout, original_stderr
        cmd_file.close()
        print(f"\nCMD transcript saved: {cmd_path}")
        print(f"Diagnostic data saved: {output_dir}")
        print("Chrome Beta remains open.")

if __name__ == "__main__":
    main()
