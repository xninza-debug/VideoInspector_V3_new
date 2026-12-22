import threading
import time
import base64
import re
from contextlib import contextmanager
from typing import Any, Dict, List

from playwright.sync_api import Browser, Playwright, TimeoutError as PlaywrightTimeoutError
from request_context_audit import summarize_headers, redact_headers


class BrowserManager:
    """Attach-only CDP manager. Observes every attached page/frame and never closes Chrome."""

    def __init__(self, cdp_config, timeline, guard):
        self.host = cdp_config["host"]
        self.port = int(cdp_config["port"])
        self.timeline = timeline
        self.guard = guard
        self.browser: Browser | None = None
        self.context = None
        self._closed = False
        self._lock = threading.RLock()
        self._callback_condition = threading.Condition(self._lock)
        self._active_callbacks = 0
        self._callback_wrappers = {}
        self._attached_pages = {}
        self._context_handlers_installed = False
        self._request_ids = {}
        self._request_counter = 0
        self._request_started = {}
        self._request_meta = {}
        self._observed_navigation_referers = {}
        self._last_stall_scan = 0.0
        self._page_ids = {}
        self._frame_ids = {}
        self._page_counter = 0
        self._frame_counter = 0
        self._late_callbacks_ignored = 0

    @property
    def cdp_url(self):
        return f"http://{self.host}:{self.port}"

    def connect(self, pw: Playwright):
        self.browser = pw.chromium.connect_over_cdp(self.cdp_url)
        contexts = self.browser.contexts
        if not contexts:
            raise RuntimeError("CDP에 연결되었지만 BrowserContext가 없습니다.")
        self.context = contexts[0]
        self._wire_context(self.context)
        self.timeline.emit(
            "BROWSER_CONNECTED",
            {"cdp_url": self.cdp_url, "contexts": len(contexts)},
        )
        return self.browser

    def _wire_context(self, context):
        self._context_page_handler = self._wrap_callback(self._on_page)
        context.on("page", self._context_page_handler)
        self._context_handlers_installed = True
        for page in list(context.pages):
            self._attach_page(page, initial=True)

    def observed_navigation_referer(self, target_url):
        """Return an exact Referer previously observed on a browser navigation request."""
        value = self._observed_navigation_referers.get(target_url)
        return value if isinstance(value, str) and value.startswith(("http://", "https://")) else None

    def _page_id(self, page):
        key = id(page)
        with self._lock:
            if key not in self._page_ids:
                self._page_counter += 1
                self._page_ids[key] = f"page-{self._page_counter:05d}"
        return self._page_ids[key]

    def _frame_id(self, frame):
        key = id(frame)
        with self._lock:
            if key not in self._frame_ids:
                self._frame_counter += 1
                self._frame_ids[key] = f"frame-{self._frame_counter:06d}"
        return self._frame_ids[key]

    def _page_context(self, page):
        page_id = self._page_id(page)
        opener_id = None
        opener_url = None
        try:
            opener = page.opener()
            if opener:
                opener_id = self._page_id(opener)
                opener_url = self._safe_page_url(opener)
        except Exception:
            pass
        return {
            "page_id": page_id,
            "page_url": self._safe_page_url(page),
            "title": self._safe_title(page),
            "page_title": self._safe_title(page),
            "opener_page_id": opener_id,
            "opener_url": opener_url,
        }

    def _frame_context(self, frame):
        page = None
        try:
            page = frame.page
        except Exception:
            pass
        data = {
            "frame_id": self._frame_id(frame),
            "frame_url": self._safe_attr(frame, "url"),
            "is_main_frame": self._safe_frame_is_main(frame),
            "parent_frame_id": None,
            "parent_frame_url": self._safe_parent_frame_url(frame),
        }
        if page is not None:
            data["page_id"] = self._page_id(page)
            data["page_url"] = self._safe_page_url(page)
            data["page_title"] = self._safe_title(page)
        try:
            parent = frame.parent_frame
            if parent:
                data["parent_frame_id"] = self._frame_id(parent)
        except Exception:
            pass
        return data

    def _attach_page(self, page, initial=False):
        if self._closed:
            return
        key = id(page)
        with self._lock:
            if key in self._attached_pages:
                return
            self._attached_pages[key] = page
        handlers = {
            "request": self._on_request,
            "response": self._on_response,
            "requestfailed": self._on_request_failed,
            "requestfinished": self._on_request_finished,
            "framenavigated": self._on_frame_navigated,
            "frameattached": self._on_frame_attached,
            "framedetached": self._on_frame_detached,
            "close": self._on_page_close,
            "domcontentloaded": self._on_page_domcontentloaded,
            "load": self._on_page_load,
            "popup": self._on_page_popup,
            "websocket": self._on_websocket,
        }
        wrapped_handlers = {}
        for event_name, handler in handlers.items():
            wrapped = self._wrap_callback(handler)
            wrapped_handlers[event_name] = wrapped
        with self._lock:
            self._callback_wrappers[key] = wrapped_handlers
        try:
            for event_name, handler in wrapped_handlers.items():
                page.on(event_name, handler)
            payload = self._page_context(page)
            payload["initial"] = initial
            self.timeline.emit("PAGE_ATTACHED", payload)
            for frame in list(page.frames):
                self._frame_id(frame)
                if not initial or frame != page.main_frame:
                    self.timeline.emit("FRAME_SEEN", self._frame_context(frame))
        except Exception as exc:
            self.timeline.emit(
                "PAGE_ATTACH_ERROR",
                {
                    **self._page_context(page),
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                },
                severity="WARNING",
            )

    def _wrap_callback(self, handler):
        def wrapped(*args, **kwargs):
            with self._callback_condition:
                if self._closed:
                    self._late_callbacks_ignored += 1
                    return
                self._active_callbacks += 1
            try:
                return handler(*args, **kwargs)
            finally:
                with self._callback_condition:
                    self._active_callbacks -= 1
                    self._callback_condition.notify_all()
        return wrapped

    def _on_websocket(self, websocket):
        """Observe WebSocket lifecycle and frame metadata without persisting payloads."""
        try:
            url = self._safe_attr(websocket, "url")
            self.timeline.emit("WEBSOCKET_CREATED", {"url": url})
            for event_name, event_type in (("framesent", "WEBSOCKET_FRAME_SENT"),
                                           ("framereceived", "WEBSOCKET_FRAME_RECEIVED")):
                def handler(payload, _event_type=event_type, _url=url):
                    try:
                        opcode = payload.get("opcode") if isinstance(payload, dict) else None
                        data = payload.get("payload") if isinstance(payload, dict) else None
                        self.timeline.emit(_event_type, {
                            "url": _url, "opcode": opcode,
                            "payload_type": "text" if isinstance(data, str) else "binary",
                            "payload_length": len(data) if isinstance(data, (str, bytes, bytearray)) else None,
                            "payload_saved": False,
                        })
                    except Exception:
                        pass
                websocket.on(event_name, self._wrap_callback(handler))
            websocket.on("close", self._wrap_callback(lambda: self.timeline.emit("WEBSOCKET_CLOSED", {"url": url})))
            websocket.on("socketerror", self._wrap_callback(lambda error: self.timeline.emit(
                "WEBSOCKET_ERROR", {"url": url, "error": str(error)[:500]}, severity="WARNING")))
        except Exception as exc:
            self.timeline.emit("WEBSOCKET_ATTACH_ERROR", {"error": str(exc)[:500]}, severity="WARNING")

    def _on_page(self, page):
        if self._closed:
            self._late_callbacks_ignored += 1
            return
        self._attach_page(page, initial=False)
        payload = self._page_context(page)
        self.timeline.emit("PAGE_CREATED", payload)
        if payload.get("opener_page_id"):
            self.timeline.emit(
                "PAGE_OPENED_FROM_PAGE",
                {
                    "child_page_id": payload["page_id"],
                    "opener_page_id": payload["opener_page_id"],
                    "opener_url": payload["opener_url"],
                    "child_url": payload["page_url"],
                },
            )

    def _ignore_if_closed(self):
        if self._closed:
            self._late_callbacks_ignored += 1
            return True
        return False

    def _on_request(self, request):
        if self._ignore_if_closed():
            return
        self._request_counter += 1
        request_id = f"req-{self._request_counter:08d}"
        self._request_ids[self._request_key(request)] = request_id
        self._request_started[request_id] = time.monotonic()

        headers = None
        header_error = None
        try:
            # Use Playwright's cached header property. all_headers() performs an
            # extra protocol round-trip and was observed to race CDP shutdown.
            headers = request.headers
        except Exception as exc:
            header_error = f"{type(exc).__name__}: {exc}"

        frame = None
        page = None
        try:
            frame = request.frame
            page = frame.page if frame else None
        except Exception:
            pass

        request_url = self._safe_attr(request, "url")
        if isinstance(headers, dict) and self._safe_call(request, "is_navigation_request"):
            observed_referer = headers.get("referer") or headers.get("Referer")
            if (isinstance(request_url, str) and request_url.startswith(("http://", "https://"))
                    and isinstance(observed_referer, str)
                    and observed_referer.startswith(("http://", "https://"))):
                # Keep the exact browser-observed navigation Referer in memory only.
                self._observed_navigation_referers[request_url] = observed_referer
                if len(self._observed_navigation_referers) > 2048:
                    self._observed_navigation_referers.pop(next(iter(self._observed_navigation_referers)))

        data = {
            "request_id": request_id,
            "url": self._safe_attr(request, "url"),
            "method": self._safe_attr(request, "method"),
            "resource_type": self._safe_attr(request, "resource_type"),
            "is_navigation_request": self._safe_call(request, "is_navigation_request"),
            "headers": redact_headers(headers),
            "request_context": summarize_headers(headers),
            "header_error": header_error,
            "request_class_hint": self._request_class_hint(
                self._safe_attr(request, "url"), headers
            ),
            "key_resource_candidate": self._is_key_resource_candidate(self._safe_attr(request, "url")),
            "key_material_captured": False,
            "request_started_monotonic": self._request_started.get(request_id),
        }
        if page:
            data.update(self._page_context(page))
        if frame:
            data.update(self._frame_context(frame))
        data["page_url_at_event"] = data.get("page_url")
        data["page_title_at_event"] = data.get("page_title") or data.get("title")
        data["page_site_at_event"] = self._safe_url_host(data.get("page_url_at_event"))
        data["frame_url_at_event"] = data.get("frame_url")
        self._request_meta[request_id] = {
            "url": data.get("url"),
            "resource_type": data.get("resource_type"),
            "page_url": data.get("page_url_at_event"),
            "page_title": data.get("page_title_at_event"),
            "page_site": data.get("page_site_at_event"),
            "started_monotonic": self._request_started.get(request_id),
            "stall_reported": False,
        }
        try:
            data["post_data_present"] = request.post_data is not None
        except Exception:
            data["post_data_present"] = None
        try:
            redirected_from = request.redirected_from
            if redirected_from:
                data["redirected_from_request_id"] = self._request_ids.get(
                    self._request_key(redirected_from)
                )
                data["redirected_from_url"] = self._safe_attr(
                    redirected_from, "url"
                )
        except Exception:
            pass
        self.guard.emit_repetition_aware("NETWORK_REQUEST", data)
        # Explicit, lightweight media-pipeline markers feed the shared live
        # status panel in both V3 FULL (5) and TVMON (52). The full request
        # event above remains intact; these are additional audit counters.
        hint = data.get("request_class_hint") or ""
        if hint.startswith("PLAYLIST"):
            self.timeline.emit("MANIFEST_REQUEST_CANDIDATE", {
                "request_id": request_id, "url": request_url,
                "page_url": data.get("page_url_at_event"),
            })
        elif hint == "KEY_CANDIDATE" or data.get("key_resource_candidate"):
            self.timeline.emit("KEY_REQUEST_CANDIDATE", {
                "request_id": request_id, "url": request_url,
                "page_url": data.get("page_url_at_event"),
            })
        elif hint == "MEDIA_SEGMENT_OR_FILE_CANDIDATE":
            self.timeline.emit("MEDIA_REQUEST_CANDIDATE", {
                "request_id": request_id, "url": request_url,
                "page_url": data.get("page_url_at_event"),
            })

    def _on_response(self, response):
        if self._ignore_if_closed():
            return
        request = None
        try:
            request = response.request
        except Exception:
            pass
        request_id = self._request_ids.get(self._request_key(request)) if request else None
        data = {
            "request_id": request_id,
            "url": self._safe_attr(response, "url"),
            "status": self._safe_attr(response, "status"),
            "status_text": self._safe_attr(response, "status_text"),
            "ok": self._safe_attr(response, "ok"),
            "headers": None,
            "content_type": None,
            "header_error": None,
            "request_url": self._safe_attr(request, "url") if request else None,
            "request_class_hint": self._request_class_hint(
                self._safe_attr(request, "url") if request else None, None
            ),
            "key_resource_candidate": self._is_key_resource_candidate(self._safe_attr(request, "url") if request else self._safe_attr(response, "url")),
            "key_material_captured": False,
            "response_class_hint": None,
            "response_received_monotonic": time.monotonic(),
        }
        if request:
            try:
                frame = request.frame
                if frame:
                    data.update(self._frame_context(frame))
            except Exception:
                pass
        data["page_url_at_event"] = data.get("page_url")
        data["page_title_at_event"] = data.get("page_title") or data.get("title")
        data["page_site_at_event"] = self._safe_url_host(data.get("page_url_at_event"))
        data["frame_url_at_event"] = data.get("frame_url")
        try:
            if request:
                data["method"] = self._safe_attr(request, "method")
                data["resource_type"] = self._safe_attr(request, "resource_type")
        except Exception:
            pass
        try:
            # response.headers is cached and avoids a second CDP round-trip.
            raw_response_headers = response.headers
            data["headers"] = redact_headers(raw_response_headers)
            headers = raw_response_headers or {}
            data["content_type"] = headers.get("content-type")
            data["content_length"] = headers.get("content-length")
            data["content_range"] = headers.get("content-range")
            data["accept_ranges"] = headers.get("accept-ranges")
            data["content_encoding"] = headers.get("content-encoding")
            data["response_class_hint"] = self._response_class_hint(
                data["content_type"]
            )
        except Exception as exc:
            data["header_error"] = f"{type(exc).__name__}: {exc}"
        # Capture only small HLS/DASH manifest bodies. Never capture media segments,
        # keys, arbitrary JSON, or page content. Body capture is bounded and auditable.
        url_text = str(data.get("url") or "").lower().split("?", 1)[0]
        mime_text = str(data.get("content_type") or "").lower()
        is_manifest = (url_text.endswith((".m3u8", ".mpd")) or
                       "mpegurl" in mime_text or "dash+xml" in mime_text)
        if is_manifest:
            limit = 2 * 1024 * 1024
            try:
                body = response.body()
                if len(body) <= limit:
                    data["manifest_body_base64"] = base64.b64encode(body).decode("ascii")
                    data["manifest_body_bytes"] = len(body)
                    data["manifest_body_capture"] = "CAPTURED"
                else:
                    data["manifest_body_capture"] = "TOO_LARGE"
                    data["manifest_body_bytes"] = len(body)
            except Exception as exc:
                data["manifest_body_capture"] = "FAILED"
                data["manifest_body_error"] = f"{type(exc).__name__}: {exc}"
        # WebVTT is small text metadata that can map timeline offsets to
        # storyboard image URLs/coordinates. Capture bounded text only; never
        # capture image or video response bodies here.
        response_url = self._safe_attr(response, "url") or ""
        content_type = str(data.get("content_type") or "").lower()
        is_webvtt = response_url.lower().split("?", 1)[0].endswith((".vtt", ".webvtt")) or "text/vtt" in content_type
        if is_webvtt:
            limit = 1024 * 1024
            try:
                body = response.body()
                if len(body) <= limit:
                    data["timed_text_body_base64"] = base64.b64encode(body).decode("ascii")
                    data["timed_text_body_bytes"] = len(body)
                    data["timed_text_body_capture"] = "CAPTURED"
                else:
                    data["timed_text_body_capture"] = "TOO_LARGE"
                    data["timed_text_body_bytes"] = len(body)
            except Exception as exc:
                data["timed_text_body_capture"] = "FAILED"
                data["timed_text_body_error"] = f"{type(exc).__name__}: {exc}"
        self.guard.emit_repetition_aware("NETWORK_RESPONSE", data)
        status_code = data.get("status")
        status_group = "2XX" if isinstance(status_code, int) and 200 <= status_code < 300 else "NON_2XX"
        response_hint = data.get("response_class_hint") or ""
        response_url_path = str(data.get("url") or "").lower().split("?", 1)[0]
        is_manifest_response = (response_hint == "PLAYLIST_RESPONSE" or
                                response_url_path.endswith((".m3u8", ".mpd")))
        if is_manifest_response:
            self.timeline.emit(f"MANIFEST_RESPONSE_HTTP_{status_group}", {
                "request_id": request_id, "url": data.get("url"), "status": status_code,
                "page_url": data.get("page_url_at_event"),
            })
        elif (response_hint in ("MEDIA_DATA_RESPONSE", "MEDIA_TYPE_RESPONSE", "BINARY_RESPONSE_UNCLASSIFIED")
              or response_url_path.endswith((".mp4", ".m4v", ".webm", ".ts", ".m4s", ".cmfv", ".cmfa", ".aac"))):
            self.timeline.emit(f"MEDIA_RESPONSE_HTTP_{status_group}", {
                "request_id": request_id, "url": data.get("url"), "status": status_code,
                "page_url": data.get("page_url_at_event"),
            })
        if data.get("key_resource_candidate"):
            safe_status = str(status_code) if isinstance(status_code, int) else "UNKNOWN"
            self.timeline.emit(f"KEY_RESPONSE_HTTP_{safe_status}", {
                "request_id": request_id, "url": data.get("url"), "status": status_code,
                "page_url": data.get("page_url_at_event"),
            })

    def _on_request_failed(self, request):
        if self._ignore_if_closed():
            return
        request_id = self._request_ids.get(self._request_key(request))
        started = self._request_started.get(request_id)
        data = {
            "request_id": request_id,
            "url": self._safe_attr(request, "url"),
            "method": self._safe_attr(request, "method"),
            "frame_url": self._safe_frame_url(request),
            "failure": self._safe_call(request, "failure"),
            "duration_ms": round((time.monotonic() - started) * 1000, 2) if started else None,
            "completion_state": "FAILED",
        }
        try:
            frame = request.frame
            if frame:
                data.update(self._frame_context(frame))
        except Exception:
            pass
        self.timeline.emit("NETWORK_REQUEST_FAILED", data, severity="WARNING")
        if request_id:
            self._request_started.pop(request_id, None)
            self._request_meta.pop(request_id, None)
            self._request_ids.pop(self._request_key(request), None)

    def _on_request_finished(self, request):
        if self._ignore_if_closed():
            return
        request_id = self._request_ids.get(self._request_key(request))
        started = self._request_started.get(request_id)
        data = {
            "request_id": request_id,
            "url": self._safe_attr(request, "url"),
            "method": self._safe_attr(request, "method"),
            "frame_url": self._safe_frame_url(request),
            "duration_ms": round((time.monotonic() - started) * 1000, 2) if started else None,
            "completion_state": "FINISHED",
        }
        try:
            frame = request.frame
            if frame:
                data.update(self._frame_context(frame))
        except Exception:
            pass
        self.timeline.emit("NETWORK_REQUEST_FINISHED", data)
        if request_id:
            self._request_started.pop(request_id, None)
            self._request_meta.pop(request_id, None)
            self._request_ids.pop(self._request_key(request), None)

    def _on_frame_navigated(self, frame):
        if self._ignore_if_closed():
            return
        data = self._frame_context(frame)
        data["navigation_url"] = self._safe_attr(frame, "url")
        self.timeline.emit("FRAME_NAVIGATED", data)

    def _on_frame_attached(self, frame):
        if self._ignore_if_closed():
            return
        self.timeline.emit("FRAME_ATTACHED", self._frame_context(frame))

    def _on_frame_detached(self, frame):
        if self._ignore_if_closed():
            return
        self.timeline.emit("FRAME_DETACHED", self._frame_context(frame))

    def _on_page_close(self, page):
        if self._ignore_if_closed():
            return
        self.timeline.emit("PAGE_CLOSED", self._page_context(page))

    def _on_page_domcontentloaded(self, page):
        if self._ignore_if_closed():
            return
        self.timeline.emit("PAGE_DOMCONTENTLOADED", self._page_context(page))

    def _on_page_load(self, page):
        if self._ignore_if_closed():
            return
        self.timeline.emit("PAGE_LOAD", self._page_context(page))

    def _on_page_popup(self, popup):
        if self._ignore_if_closed():
            return
        self.timeline.emit("PAGE_POPUP_EVENT", self._page_context(popup))

    def list_pages(self) -> List[Dict[str, Any]]:
        if not self.context or self._closed:
            return []
        return [self._page_context(p) for p in list(self.context.pages)]

    def pages(self):
        if not self.context or self._closed:
            return []
        return list(self.context.pages)

    def _emit_stalled_requests(self, threshold_seconds=15.0):
        now = time.monotonic()
        if now - self._last_stall_scan < 2.0:
            return
        self._last_stall_scan = now
        for request_id, meta in list(self._request_meta.items()):
            started = meta.get("started_monotonic")
            if not started or meta.get("stall_reported"):
                continue
            elapsed = now - started
            if elapsed < threshold_seconds:
                continue
            meta["stall_reported"] = True
            self.timeline.emit(
                "NETWORK_REQUEST_STALLED",
                {
                    "request_id": request_id,
                    "url": meta.get("url"),
                    "resource_type": meta.get("resource_type"),
                    "page_url": meta.get("page_url"),
                    "page_title": meta.get("page_title"),
                    "page_site": meta.get("page_site"),
                    "elapsed_ms": round(elapsed * 1000, 2),
                    "threshold_ms": int(threshold_seconds * 1000),
                    "diagnosis": "REQUEST_PENDING_AT_THRESHOLD_NOT_PROOF_OF_TRAFFIC_THROTTLING",
                },
                severity="WARNING",
            )

    def pump_events(self, timeout_ms=100):
        if self._closed or not self.context:
            return
        self._emit_stalled_requests()
        try:
            live = None
            for page in list(self.context.pages):
                try:
                    if not page.is_closed():
                        live = page
                        break
                except Exception:
                    pass
            if live is not None:
                live.wait_for_timeout(timeout_ms)
            else:
                try:
                    self.context.wait_for_event("page", timeout=timeout_ms)
                except PlaywrightTimeoutError:
                    pass
        except Exception as exc:
            if not self._closed:
                self.timeline.emit(
                    "EVENT_PUMP_WARNING",
                    {"error_type": type(exc).__name__, "error": str(exc)},
                    severity="DEBUG",
                )

    def close(self):
        if self._closed:
            return
        # First stop accepting new callbacks, then detach listeners.  Waiting for
        # callbacks before removing listeners can deadlock shutdown when Playwright
        # has queued an event that cannot be drained until the listeners are removed.
        with self._callback_condition:
            self._closed = True
            self._callback_condition.notify_all()

        if self.context and self._context_handlers_installed:
            try:
                self.context.remove_listener("page", self._context_page_handler)
            except Exception:
                pass

        handlers = {
            "request": self._on_request,
            "response": self._on_response,
            "requestfailed": self._on_request_failed,
            "requestfinished": self._on_request_finished,
            "framenavigated": self._on_frame_navigated,
            "frameattached": self._on_frame_attached,
            "framedetached": self._on_frame_detached,
            "close": self._on_page_close,
            "domcontentloaded": self._on_page_domcontentloaded,
            "load": self._on_page_load,
            "popup": self._on_page_popup,
        }
        for page_key, page in list(self._attached_pages.items()):
            registered = self._callback_wrappers.get(page_key, {})
            for event_name, handler in handlers.items():
                try:
                    page.remove_listener(event_name, registered.get(event_name, handler))
                except Exception:
                    pass

        self._observed_navigation_referers.clear()
        self.timeline.emit(
            "BROWSER_DETACH",
            {
                "reason": "VideoInspector stopped; listeners removed; Chrome Beta left running",
                "pages_seen": len(self._page_ids),
                "frames_seen": len(self._frame_ids),
                "requests_seen": self._request_counter,
                "active_callbacks_after_detach": self._active_callbacks,
                "shutdown_callback_guard_enabled": True,
            },
        )

    def wait_for_callbacks(self, timeout_seconds=10.0):
        deadline = time.monotonic() + max(0.0, float(timeout_seconds))
        with self._callback_condition:
            while self._active_callbacks:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return False
                self._callback_condition.wait(timeout=remaining)
            return True

    @property
    def active_callbacks(self):
        with self._lock:
            return self._active_callbacks

    @staticmethod
    def _request_key(request):
        try:
            impl = request._impl_obj
            return getattr(impl, "_guid", None) or id(request)
        except Exception:
            return id(request)

    @staticmethod
    def _response_class_hint(content_type):
        mime = (content_type or "").lower().split(";", 1)[0].strip()
        if "mpegurl" in mime or "m3u" in mime:
            return "PLAYLIST_RESPONSE"
        if mime in ("video/mp2t", "video/mp4", "audio/aac", "audio/mp4"):
            return "MEDIA_DATA_RESPONSE"
        if mime.startswith("video/") or mime.startswith("audio/"):
            return "MEDIA_TYPE_RESPONSE"
        if mime in ("application/octet-stream", "binary/octet-stream"):
            return "BINARY_RESPONSE_UNCLASSIFIED"
        if mime.startswith("image/"):
            return "IMAGE_RESPONSE"
        return "NON_MEDIA_OR_UNKNOWN_RESPONSE"

    @staticmethod
    def _is_key_resource_candidate(url):
        """Heuristic only: flags likely key endpoints without reading key bytes."""
        text = str(url or "").lower().split("?", 1)[0]
        return bool(re.search(r"(?:^|[/._-])(?:key|keys|aes|drmkey)(?:[/._-]|$)", text))

    @staticmethod
    def _request_class_hint(url, headers):
        text = (url or "").lower()
        if any(t in text for t in (".m3u8", "mpegurl", "playlist")):
            return "PLAYLIST_CANDIDATE"
        if any(t in text for t in ("/key/", ".key", "key.bin")):
            return "KEY_CANDIDATE"
        if any(
            t in text
            for t in (
                ".ts", ".m4s", ".mp4", ".aac", ".m4a",
                ".cmfv", ".cmfa", ".mpd", ".webm", ".m4v"
            )
        ):
            return "MEDIA_SEGMENT_OR_FILE_CANDIDATE"
        if headers and "application/vnd.apple.mpegurl" in str(
            headers.get("accept", "")
        ).lower():
            return "PLAYLIST_ACCEPT_CANDIDATE"
        return "UNCLASSIFIED_REQUEST"

    @staticmethod
    def _safe_url_host(url):
        try:
            from urllib.parse import urlsplit
            return (urlsplit(str(url or "")).hostname or "").lower() or None
        except Exception:
            return None

    @staticmethod
    def _safe_attr(obj, name):
        try:
            return getattr(obj, name)
        except Exception:
            return None

    @staticmethod
    def _safe_call(obj, name):
        try:
            return getattr(obj, name)()
        except Exception:
            return None

    @staticmethod
    def _safe_page_url(page):
        try:
            return page.url
        except Exception:
            return None

    @staticmethod
    def _safe_title(page):
        try:
            return page.title()
        except Exception:
            return None

    @staticmethod
    def _safe_frame_url(request):
        try:
            frame = request.frame
            return frame.url if frame else None
        except Exception:
            return None

    @staticmethod
    def _safe_frame_is_main(frame):
        try:
            return frame.parent_frame is None
        except Exception:
            return None

    @staticmethod
    def _safe_parent_frame_url(frame):
        try:
            parent = frame.parent_frame
            return parent.url if parent else None
        except Exception:
            return None
