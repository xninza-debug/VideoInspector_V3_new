"""Discover video-related frames and series episode links; optionally open isolated tabs.

This module does not bypass access controls, retrieve credentials, or decrypt media.
It uses the already attached Chrome context so ordinary user session state remains
within the same browser profile. It never closes user tabs or Chrome.
"""
from __future__ import annotations

import re
import time
from urllib.parse import urlsplit
from request_context_audit import same_site_relation

AD_HINTS = ("doubleclick", "googlesyndication", "adservice", "popunder", "exoclick",
            "trafficjunky", "banner", "advert", "vast", "preroll")
VIDEO_HINTS = ("player", "video", "embed", "watch", "play", "stream", "movie", "episode")
EPISODE_RE = re.compile(r"(?i)(?:episode|ep\.?|회|화|season|series|/e\d+|/\d{1,4}(?:/|$))")

SCAN_SCRIPT = r"""() => {
 const out={frames:[],episodes:[],media:[]};
 const abs=u=>{try{return new URL(u,location.href).href}catch(_){return null}};
 const ad=u=>/(doubleclick|googlesyndication|adservice|popunder|exoclick|trafficjunky|banner|advert|vast|preroll)/i.test(u||'');
 for(const el of Array.from(document.querySelectorAll('iframe,frame'))){
   const src=abs(el.getAttribute('src')||el.src||''); if(!src) continue;
   const r=el.getBoundingClientRect();
   out.frames.push({url:src,title:el.title||null,id:el.id||null,name:el.name||null,
     width:Math.round(r.width||0),height:Math.round(r.height||0),visible:!!(r.width&&r.height),ad_hint:ad(src)});
 }
 for(const a of Array.from(document.querySelectorAll('a[href]'))){
   const href=abs(a.getAttribute('href')); if(!href || !/^https?:/i.test(href) || ad(href)) continue;
   const label=(a.innerText||a.getAttribute('aria-label')||a.title||'').trim().slice(0,180);
   const text=(href+' '+label).toLowerCase();
   if(/episode|season|series|회|화|에피소드|다음편|이전편|next|previous|\bep\b|\bs\d+e\d+\b/i.test(text)) {
      const context=(a.closest('li,[role=option],[class*=episode],[class*=chapter]')?.innerText||a.parentElement?.parentElement?.innerText||'').trim().slice(0,260);
      const data={}; for(const k of ['data-episode','data-episode-id','data-season','data-id']) if(a.hasAttribute(k)) data[k]=a.getAttribute(k);
      const num=(href+' '+label+' '+context).match(/(?:episode|ep\.?|제?\s*)(\d{1,4})(?:회|화)?/i);
      out.episodes.push({url:href,label,context,rel:a.rel||null,aria_label:a.getAttribute('aria-label'),title:a.title||null,data,episode_number_hint:num?Number(num[1]):null,visible:!!(a.getClientRects().length)});
   }
 }
 for(const v of Array.from(document.querySelectorAll('video,source'))){
   const src=abs(v.currentSrc||v.src||v.getAttribute('src')||'');
   if(src) out.media.push({url:src,tag:v.tagName.toLowerCase(),type:v.type||null});
 }
 return out;
}"""


class SeparateTabAnalyzer:
    def __init__(self, manager, timeline, config=None):
        self.manager = manager
        self.timeline = timeline
        self.config = config or {}
        self.enabled = bool(self.config.get("enabled", True))
        self.auto_open_frames = bool(self.config.get("auto_open_video_frames", True))
        self.auto_open_episodes = bool(self.config.get("auto_open_episode_pages", False))
        self.max_new_tabs = max(1, int(self.config.get("max_new_tabs_per_session", 12)))
        self.max_episodes = max(1, int(self.config.get("max_episode_candidates_per_page", 100)))
        self.interval = max(2.0, float(self.config.get("scan_interval_seconds", 8)))
        self._next_scan = 0.0
        self._seen_frames = set()
        self._seen_episodes = set()
        self._seen_media = set()
        self._opened = set()
        self._tab_count = 0
        self._opened_tabs = {}
        self._last_playback_poll = {}

    @staticmethod
    def _valid_http(url):
        try:
            p = urlsplit(url)
            return p.scheme in ("http", "https") and bool(p.netloc) and len(url) < 4096
        except Exception:
            return False

    @staticmethod
    def _video_candidate(row):
        url = (row.get("url") or "").lower()
        label = (row.get("title") or "").lower()
        if row.get("ad_hint") or any(h in url for h in AD_HINTS):
            return False
        # Visibility alone is too broad: ad slots and social widgets are often
        # visible. Require semantic hints or a substantial player-sized frame.
        large_player_area = int(row.get("width") or 0) >= 400 and int(row.get("height") or 0) >= 240
        return bool(any(h in url or h in label for h in VIDEO_HINTS) or large_player_area)

    def poll(self):
        if not self.enabled:
            return
        now = time.monotonic()
        if now < self._next_scan:
            self._poll_opened_tabs()
            return
        self._next_scan = now + self.interval
        for page in self.manager.pages():
            try:
                if page.is_closed() or page.url.startswith(("chrome://", "devtools://")):
                    continue
                page_context = self.manager._page_context(page)
                page_frames = list(getattr(page, "frames", []) or [page])
            except Exception as exc:
                self.timeline.emit("SEPARATE_TAB_SCAN_FAILED", {
                    "page_url": getattr(page, "url", None), "error_type": type(exc).__name__,
                    "error": str(exc)[:500], "diagnosis": "PAGE_SCAN_UNAVAILABLE"}, severity="WARNING")
                continue
            for source_frame in page_frames:
                try:
                    result = source_frame.evaluate(SCAN_SCRIPT)
                    if not isinstance(result, dict):
                        raise TypeError("Frame scan returned a non-object result")
                    frame_context = self.manager._frame_context(source_frame) if source_frame is not page else {}
                    source_context = {**page_context, **frame_context}
                except Exception as exc:
                    self.timeline.emit("SEPARATE_TAB_SCAN_FAILED", {
                        **page_context, "source_frame_url": getattr(source_frame, "url", None),
                        "error_type": type(exc).__name__, "error": str(exc)[:500],
                        "diagnosis": "FRAME_SCAN_UNAVAILABLE"}, severity="WARNING")
                    continue
                for row in result.get("frames", []):
                    url = row.get("url")
                    if not self._valid_http(url):
                        continue
                    key = (page_context["page_id"], source_context.get("frame_url"), url)
                    if key in self._seen_frames:
                        continue
                    self._seen_frames.add(key)
                    candidate = self._video_candidate(row)
                    payload = {**source_context, **row, "source_frame_url": source_context.get("frame_url"),
                               "candidate_type": "IFRAME_VIDEO_CANDIDATE" if candidate else "IFRAME_UNCLASSIFIED",
                               "classification_is_heuristic": True}
                    self.timeline.emit("VIDEO_FRAME_CANDIDATE", payload)
                    if candidate and self.auto_open_frames:
                        self._open(page, url, source_context, "iframe")
                episode_rows = result.get("episodes", [])[:self.max_episodes]
                for row in episode_rows:
                    url = row.get("url")
                    if not self._valid_http(url):
                        continue
                    key = (page_context["page_id"], source_context.get("frame_url"), url)
                    if key in self._seen_episodes:
                        continue
                    self._seen_episodes.add(key)
                    evidence = sum(bool(row.get(k)) for k in ("label", "context", "aria_label", "data")) + (1 if row.get("episode_number_hint") is not None else 0)
                    self.timeline.emit("EPISODE_LINK_CANDIDATE", {
                        **source_context, **row, "discovery_method": "dom_anchor_with_parent_context",
                        "episode_identity_confirmed": False,
                        "episode_evidence_score": evidence,
                        "episode_identity_status": "STRONG_CANDIDATE" if evidence >= 3 else "WEAK_CANDIDATE"}, severity="INFO")
                    if self.auto_open_episodes:
                        self._open(page, url, source_context, "episode")
                for row in result.get("media", []):
                    url = row.get("url")
                    media_key = (page_context["page_id"], source_context.get("frame_url"), url)
                    if self._valid_http(url) and media_key not in self._seen_media:
                        self._seen_media.add(media_key)
                        self.timeline.emit("PAGE_MEDIA_ELEMENT_SOURCE", {**source_context, **row}, severity="DEBUG")
        self._poll_opened_tabs()

    def _poll_opened_tabs(self):
        probe = r"""() => Array.from(document.querySelectorAll('video')).map(v => ({
          current_time: Number.isFinite(v.currentTime) ? v.currentTime : null,
          duration: Number.isFinite(v.duration) ? v.duration : null,
          paused: !!v.paused, ended: !!v.ended, ready_state: Number(v.readyState||0),
          network_state: Number(v.networkState||0), width: Number(v.videoWidth||0),
          height: Number(v.videoHeight||0), src_present: !!(v.currentSrc||v.src),
          current_src_host: (()=>{try{return new URL(v.currentSrc||v.src).hostname}catch(_){return null}})()
        }))"""
        for page_id, item in list(self._opened_tabs.items()):
            page = item["page"]
            now = time.monotonic()
            if now - self._last_playback_poll.get(page_id, 0) < 3:
                continue
            self._last_playback_poll[page_id] = now
            try:
                if page.is_closed():
                    self.timeline.emit("SEPARATE_TAB_PLAYBACK_STATUS", {**item["payload"], "playback_status":"TAB_CLOSED", "video_elements":[]}, severity="WARNING")
                    continue
                tab_frames = list(getattr(page, "frames", []) or [page])
                videos = []
                frame_errors = []
                for tab_frame in tab_frames:
                    try:
                        frame_videos = tab_frame.evaluate(probe)
                        frame_url = getattr(tab_frame, "url", None)
                        for video in frame_videos:
                            videos.append({**video, "frame_url": frame_url})
                    except Exception as frame_exc:
                        frame_errors.append({"frame_url": getattr(tab_frame, "url", None),
                                             "error_type": type(frame_exc).__name__})
                active = [v for v in videos if v.get("ready_state",0) >= 2 and not v.get("paused") and (v.get("current_time") or 0) > 0]
                ready = [v for v in videos if v.get("ready_state",0) >= 2]
                status = "PLAYING" if active else ("READY_NOT_PLAYING" if ready else ("VIDEO_ELEMENT_FOUND" if videos else "NO_VIDEO_ELEMENT_OBSERVED"))
                self.timeline.emit("SEPARATE_TAB_PLAYBACK_STATUS", {**item["payload"], "playback_status":status,
                    "video_element_count":len(videos), "active_video_count":len(active), "video_elements":videos,
                    "frame_scan_errors":frame_errors, "checked_monotonic":now}, severity="INFO" if status == "PLAYING" else "DEBUG")
            except Exception as exc:
                self.timeline.emit("SEPARATE_TAB_PLAYBACK_CHECK_FAILED", {**item["payload"],
                    "error_type":type(exc).__name__, "error":str(exc)[:400]}, severity="WARNING")

    def _open(self, source_page, url, source_context, kind):
        if url in self._opened or self._tab_count >= self.max_new_tabs:
            return
        self._opened.add(url)
        self._tab_count += 1
        candidate_id = f"isolated-{self._tab_count:04d}"
        payload = {**source_context, "candidate_id": candidate_id, "candidate_url": url,
                   "candidate_kind": kind, "open_method": "same_attached_browser_context_new_page",
                   "same_context_session_state": True,
                   "referer_preserved": False,
                   "source_target_relation": same_site_relation(source_context.get("page_url"), url),
                   "browser_context_cookies": "BROWSER_MANAGED_NOT_EXPORTED",
                   "max_new_tabs_per_session": self.max_new_tabs}
        self.timeline.emit("SEPARATE_TAB_OPEN_REQUESTED", payload)
        try:
            tab = source_page.context.new_page()
            self.manager._attach_page(tab, initial=False)
            try:
                tab.goto(url, wait_until="domcontentloaded", timeout=int(self.config.get("navigation_timeout_ms", 15000)))
                status = "OPENED"
                error = None
            except Exception as exc:
                status = "OPENED_NAVIGATION_INCOMPLETE"
                error = f"{type(exc).__name__}: {exc}"[:800]
            tab_page_id = self.manager._page_id(tab)
            self._opened_tabs[tab_page_id] = {"page": tab, "payload": {**payload, "tab_page_id": tab_page_id}}
            self.timeline.emit("SEPARATE_TAB_OPEN_RESULT", {
                **payload, "status": status, "tab_page_id": tab_page_id,
                "tab_url": self.manager._safe_page_url(tab), "tab_title": self.manager._safe_title(tab),
                "error": error,
                "note": "A new tab uses the same browser context, but top-level navigation may not preserve the original iframe Referer or parent-page messaging."},
                severity="INFO" if status == "OPENED" else "WARNING")
        except Exception as exc:
            self.timeline.emit("SEPARATE_TAB_OPEN_FAILED", {
                **payload, "error_type": type(exc).__name__, "error": str(exc)[:800],
                "diagnosis": "TAB_CREATION_OR_NAVIGATION_FAILED"}, severity="WARNING")
