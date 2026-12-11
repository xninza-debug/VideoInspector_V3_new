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
from adaptive_interference_engine import AdaptiveInterferenceEngine

AD_HINTS = ("doubleclick", "googlesyndication", "adservice", "popunder", "exoclick",
            "trafficjunky", "banner", "advert", "vast", "preroll")
VIDEO_HINTS = ("player", "video", "embed", "watch", "play", "stream", "movie", "episode")
EPISODE_RE = re.compile(r"(?i)(?:episode|ep\.?|회|화|season|series|/e\d+|/\d{1,4}(?:/|$))")

SCAN_SCRIPT = r"""() => {
 // Discover iframe/frame candidates plus nested frame context supplied by the outer collector.
 const out={frames:[],episodes:[],media:[],players:[],scripts:[],blob_sources:[],interference_signals:[]};
 const safe=(fn,fb=null)=>{try{return fn()}catch(_){return fb}};
 const abs=u=>{try{return new URL(u,location.href).href}catch(_){return null}};
 const ad=u=>/(doubleclick|googlesyndication|adservice|popunder|exoclick|trafficjunky|banner|advert|vast|preroll)/i.test(u||'');
 const roots=[document], seenRoots=new Set(), all=[];
 while(roots.length){const r=roots.shift();if(!r||seenRoots.has(r))continue;seenRoots.add(r);
   safe(()=>r.querySelectorAll('*'),[]).forEach(el=>{all.push(el);if(el.shadowRoot)roots.push(el.shadowRoot)});
 }
 for(const el of all.filter(x=>/^(IFRAME|FRAME)$/.test(x.tagName))){
   const src=abs(el.getAttribute('src')||el.src||'');if(!src)continue;
   const r=el.getBoundingClientRect();
   out.frames.push({url:src,title:el.title||null,id:el.id||null,name:el.name||null,
     width:Math.round(r.width||0),height:Math.round(r.height||0),visible:!!(r.width&&r.height),ad_hint:ad(src),
     sandbox:el.getAttribute('sandbox'),allow:el.getAttribute('allow'),loading:el.loading||null});
 }
 for(const el of all.filter(x=>/^(VIDEO|AUDIO)$/.test(x.tagName))){
   const src=abs(el.currentSrc||el.src||el.getAttribute('src')||'');
   const r=el.getBoundingClientRect();
   const context=safe(()=>{let n=el,o=[];for(let i=0;n&&i<5;i++,n=n.parentElement)o.push((n.id||'')+' '+(typeof n.className==='string'?n.className:''));return o.join(' ')},'');
   const role=/(^|[\s_-])(ad|ads|advert|advertisement|sponsor|preroll|vast)([\s_-]|$)/i.test(context)?'AD':
     (/preview|thumbnail|teaser/i.test(context)?'PREVIEW':
     ((r.width>=500&&r.height>=280)?'MAIN_CANDIDATE':'UNKNOWN'));
   const srcObject=el.srcObject;
   out.media.push({url:src||null,tag:el.tagName.toLowerCase(),type:el.getAttribute('type'),
     src_attribute:el.getAttribute('src'),src_object_present:!!srcObject,
     src_object_type:srcObject?.constructor?.name||null,blob_url:(src||'').startsWith('blob:'),
     current_time:Number.isFinite(el.currentTime)?el.currentTime:null,duration:Number.isFinite(el.duration)?el.duration:null,
     paused:!!el.paused,ended:!!el.ended,ready_state:el.readyState,network_state:el.networkState,
     video_width:el.videoWidth||0,video_height:el.videoHeight||0,poster:el.poster||null,
     width:Math.round(r.width||0),height:Math.round(r.height||0),role});
   if((src||'').startsWith('blob:')||srcObject)out.blob_sources.push({url:src||null,tag:el.tagName.toLowerCase(),src_object_type:srcObject?.constructor?.name||null});
 }
 const signatures=[
  ['DPlayer',/dplayer/i],['Video.js',/videojs/i],['JW Player',/jwplayer/i],['Plyr',/\bplyr\b/i],
  ['ArtPlayer',/artplayer/i],['Hls.js',/\bhls\.js|hlsjs/i],['Shaka',/shaka/i],['Clappr',/clappr/i],
  ['Flowplayer',/flowplayer/i],['MediaElement',/mediaelement|mejs/i],['THEOplayer',/theoplayer/i]
 ];
 const text=(location.href+' '+safe(()=>document.title,'')+' '+all.slice(0,2500).map(e=>(e.id||'')+' '+(typeof e.className==='string'?e.className:'')+' '+e.tagName).join(' ')).slice(0,120000);
 for(const [name,re] of signatures)if(re.test(text)||safe(()=>!!window[name.replace(/[^a-z]/gi,'')],false))out.players.push({name,evidence:'DOM_OR_GLOBAL_SIGNATURE'});
 for(const sc of Array.from(document.scripts).slice(0,500)){
   const src=sc.src||'';if(src&&/(player|video|hls|dash|jwplayer|dplayer|shaka|clappr)/i.test(src))out.scripts.push({src:abs(src),type:sc.type||null});
 }
 for(const a of Array.from(document.querySelectorAll('a[href]'))){
   const href=abs(a.getAttribute('href'));if(!href||!/^https?:/i.test(href)||ad(href))continue;
   const label=(a.innerText||a.getAttribute('aria-label')||a.title||'').trim().slice(0,180);
   const text=(href+' '+label).toLowerCase();
   if(/episode|season|series|회|화|에피소드|다음편|이전편|next|previous|\bep\b|\bs\d+e\d+\b/i.test(text)){
     const context=(a.closest('li,[role=option],[class*=episode],[class*=chapter]')?.innerText||a.parentElement?.parentElement?.innerText||'').trim().slice(0,260);
     const num=(href+' '+label+' '+context).match(/(?:episode|ep\.?|제?\s*)(\d{1,4})(?:회|화)?/i);
     out.episodes.push({url:href,label,context,episode_number_hint:num?Number(num[1]):null,visible:!!a.getClientRects().length});
   }
 }
 const visibleText=safe(()=>document.body?.innerText||'','').slice(0,30000);
 if(/developer tools.{0,40}(?:open|detected|close|disable)|(?:open|detected).{0,40}developer tools|devtools.{0,40}(?:open|detected|close)|개발자 도구.{0,40}(?:열려|감지|닫|종료)/i.test(visibleText))out.interference_signals.push('DEVTOOLS_DETECTED');
 if(/access denied|forbidden|접근이 거부|접근할 수 없/i.test(visibleText))out.interference_signals.push('ACCESS_DENIED_NOTICE');
 if(/player.{0,30}blocked|playback.{0,30}blocked|재생.{0,20}차단/i.test(visibleText))out.interference_signals.push('PLAYER_BLOCK_NOTICE');
 return out;
}"""


class SeparateTabAnalyzer:
    def __init__(self, manager, timeline, config=None):
        self.manager = manager
        self.timeline = timeline
        self.config = config or {}
        self.enabled = bool(self.config.get("enabled", True))
        self.auto_open_frames = bool(self.config.get("auto_open_video_frames", False))
        self.fallback_on_disruption = bool(self.config.get("fallback_on_disruption", True))
        self.navigation_window = max(10.0, float(self.config.get("navigation_churn_window_seconds", 45)))
        self.navigation_threshold = max(1, int(self.config.get("navigation_churn_threshold", 2)))
        self.max_tabs_per_source_page = max(1, int(self.config.get("max_tabs_per_source_page", 2)))
        self._page_url_history = {}
        self._disruption_state = {}
        self.interference_engine = AdaptiveInterferenceEngine(
            self.navigation_window, self.navigation_threshold)
        self._source_tab_counts = {}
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
        self._last_source_video_times = {}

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
            page_id = page_context["page_id"]
            current_url = page_context.get("page_url")
            queued_player_frames = []
            scan_results = []
            for source_frame in page_frames:
                try:
                    result = source_frame.evaluate(SCAN_SCRIPT)
                    if not isinstance(result, dict):
                        raise TypeError("Frame scan returned a non-object result")
                    scan_results.append(result)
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
                    candidate = self._video_candidate(row)
                    # Keep candidates eligible on every poll. A candidate first seen
                    # before disruption must remain available if disruption appears later.
                    if candidate:
                        queued_player_frames.append((url, source_context, row))
                    if key in self._seen_frames:
                        if candidate and self.auto_open_frames:
                            self._open(page, url, source_context, "iframe_explicit_config")
                        continue
                    self._seen_frames.add(key)
                    payload = {**source_context, **row, "source_frame_url": source_context.get("frame_url"),
                               "candidate_type": "IFRAME_VIDEO_CANDIDATE" if candidate else "IFRAME_UNCLASSIFIED",
                               "classification_is_heuristic": True}
                    self.timeline.emit("VIDEO_FRAME_CANDIDATE", payload)
                    if candidate and self.auto_open_frames:
                        self._open(page, url, source_context, "iframe_explicit_config")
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
            # Diagnose multiple independent signals; a plain iframe is not enough.
            # The engine retains REPEATED_MAIN_PAGE_NAVIGATION as one high-confidence signal.
            diagnosis = self.interference_engine.observe(
                page_id, current_url, scan_results, now,
                fallback_enabled=self.fallback_on_disruption,
                candidate_count=len(queued_player_frames))
            disrupted = diagnosis["disruption_detected"]
            self._disruption_state[page_id] = diagnosis
            if queued_player_frames:
                strategy = diagnosis["strategy"]
                self.timeline.emit("PLAYER_EXECUTION_STRATEGY_SELECTED", {
                    **page_context, **diagnosis, "strategy": strategy,
                    "candidate_count": len(queued_player_frames),
                    "reason": ",".join(diagnosis["reasons"]) or "NO_CONFIRMED_DISRUPTION"
                }, severity="WARNING" if (disrupted and self.fallback_on_disruption) else "INFO")
                if diagnosis["strategy"] == "SEPARATE_TAB_FALLBACK":
                    opened_for_page = self._source_tab_counts.get(page_id, 0)
                    for url, source_context, row in queued_player_frames:
                        if opened_for_page >= self.max_tabs_per_source_page:
                            break
                        if self._open(page, url, source_context, "iframe_player_fallback"):
                            opened_for_page += 1
                    self._source_tab_counts[page_id] = opened_for_page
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
                previous = self._last_video_times.get(page_id, {}) if hasattr(self, "_last_video_times") else {}
                current_times = {str(i): v.get("current_time") for i, v in enumerate(videos)}
                progressed = []
                for i, v in enumerate(videos):
                    old = previous.get(str(i))
                    cur = v.get("current_time")
                    if (v.get("ready_state",0) >= 2 and not v.get("paused") and
                        isinstance(cur,(int,float)) and isinstance(old,(int,float)) and cur > old + 0.15):
                        progressed.append(v)
                if not hasattr(self, "_last_video_times"): self._last_video_times = {}
                self._last_video_times[page_id] = current_times
                active = [v for v in videos if v.get("ready_state",0) >= 2 and not v.get("paused") and (v.get("current_time") or 0) > 0]
                ready = [v for v in videos if v.get("ready_state",0) >= 2]
                status = ("PLAYBACK_PROGRESS_CONFIRMED" if progressed else
                          "PLAYING_STATE_NO_PROGRESS_PROOF" if active else
                          "READY_NOT_PLAYING" if ready else
                          "VIDEO_ELEMENT_FOUND" if videos else "NO_VIDEO_ELEMENT_OBSERVED")
                self.timeline.emit("SEPARATE_TAB_PLAYBACK_STATUS", {**item["payload"], "playback_status":status,
                    "video_element_count":len(videos), "active_video_count":len(active),
                    "progressed_video_count":len(progressed),
                    "playback_progress_confirmed": bool(progressed), "video_elements":videos,
                    "frame_scan_errors":frame_errors, "checked_monotonic":now}, severity="INFO" if status == "PLAYBACK_PROGRESS_CONFIRMED" else "DEBUG")
                source_status = "SOURCE_PAGE_UNAVAILABLE"
                source_videos = []
                source_page = item.get("source_page")
                try:
                    if source_page and not source_page.is_closed():
                        for source_frame in list(getattr(source_page, "frames", []) or [source_page]):
                            try:
                                for video in source_frame.evaluate(probe):
                                    source_videos.append({**video, "frame_url": getattr(source_frame, "url", None)})
                            except Exception:
                                pass
                        source_active = [v for v in source_videos if v.get("ready_state", 0) >= 2 and not v.get("paused")]
                        source_ready = [v for v in source_videos if v.get("ready_state", 0) >= 2]
                        source_id = item["payload"].get("page_id")
                        previous_source = self._last_source_video_times.get(source_id, {})
                        current_source = {str(i): v.get("current_time") for i, v in enumerate(source_videos)}
                        source_progressed = []
                        for i, video in enumerate(source_videos):
                            old_time = previous_source.get(str(i))
                            cur_time = video.get("current_time")
                            if (video.get("ready_state", 0) >= 2 and not video.get("paused")
                                    and isinstance(old_time, (int, float))
                                    and isinstance(cur_time, (int, float)) and cur_time > old_time + 0.15):
                                source_progressed.append(video)
                        self._last_source_video_times[source_id] = current_source
                        source_status = ("PLAYBACK_PROGRESS_CONFIRMED" if source_progressed else
                                         "PLAYING_STATE_NO_PROGRESS_PROOF" if source_active else
                                         "READY_NOT_PLAYING" if source_ready else
                                         "VIDEO_ELEMENT_FOUND" if source_videos else "NO_VIDEO_ELEMENT_OBSERVED")
                except Exception:
                    source_status = "SOURCE_PAGE_CHECK_FAILED"
                self.timeline.emit("ORIGINAL_VS_SEPARATE_TAB_PLAYBACK_COMPARISON", {
                    **item["payload"], "source_page_playback_status": source_status,
                    "source_video_element_count": len(source_videos),
                    "separate_tab_playback_status": status,
                    "separate_tab_video_element_count": len(videos),
                    "comparison": "SOURCE_PLAYING_TAB_NOT_PLAYING" if source_status == "PLAYING" and status != "PLAYING" else
                                  ("BOTH_PLAYING" if source_status == "PLAYING" and status == "PLAYING" else
                                   ("NEITHER_PLAYING" if source_status != "PLAYING" and status != "PLAYING" else "TAB_PLAYING_SOURCE_NOT_PLAYING")),
                    "checked_monotonic": now,
                }, severity="INFO")
            except Exception as exc:
                self.timeline.emit("SEPARATE_TAB_PLAYBACK_CHECK_FAILED", {**item["payload"],
                    "error_type":type(exc).__name__, "error":str(exc)[:400]}, severity="WARNING")

    def _open(self, source_page, url, source_context, kind):
        if url in self._opened or self._tab_count >= self.max_new_tabs:
            return False
        self._opened.add(url)
        self._tab_count += 1
        candidate_id = f"isolated-{self._tab_count:04d}"
        observed_referer = None
        try:
            observed_referer = self.manager.observed_navigation_referer(url)
        except Exception:
            observed_referer = None
        payload = {**source_context, "candidate_id": candidate_id, "candidate_url": url,
                   "candidate_kind": kind, "open_method": "same_attached_browser_context_new_page",
                   "same_context_session_state": True,
                   "referer_preserved": bool(observed_referer),
                   "referer_source": "EXACT_BROWSER_OBSERVED_NAVIGATION_HEADER" if observed_referer else "NOT_OBSERVED_NOT_SYNTHESIZED",
                   "source_target_relation": same_site_relation(source_context.get("page_url"), url),
                   "browser_context_cookies": "BROWSER_MANAGED_NOT_EXPORTED",
                   "max_new_tabs_per_session": self.max_new_tabs}
        self.timeline.emit("SEPARATE_TAB_OPEN_REQUESTED", payload)
        try:
            tab = source_page.context.new_page()
            self.manager._attach_page(tab, initial=False)
            response = None
            try:
                goto_options = {"wait_until": "domcontentloaded",
                                "timeout": int(self.config.get("navigation_timeout_ms", 15000))}
                if observed_referer:
                    goto_options["referer"] = observed_referer
                response = tab.goto(url, **goto_options)
                status = "OPENED"
                error = None
            except Exception as exc:
                status = "OPENED_NAVIGATION_INCOMPLETE"
                error = f"{type(exc).__name__}: {exc}"[:800]
            tab_page_id = self.manager._page_id(tab)
            self._opened_tabs[tab_page_id] = {"page": tab, "source_page": source_page,
                                                "payload": {**payload, "tab_page_id": tab_page_id}}
            self.timeline.emit("SEPARATE_TAB_OPEN_RESULT", {
                **payload, "status": status, "tab_page_id": tab_page_id,
                "tab_url": self.manager._safe_page_url(tab), "tab_title": self.manager._safe_title(tab),
                "navigation_http_status": (response.status if response else None),
                "navigation_response_url": (response.url if response else None),
                "error": error,
                "note": ("Exact browser-observed Referer reused for the top-level navigation." if observed_referer else
                         "No exact browser-observed Referer was available; none was fabricated. Parent-page messaging may still be required.")},
                severity="INFO" if status == "OPENED" else "WARNING")
        except Exception as exc:
            self.timeline.emit("SEPARATE_TAB_OPEN_FAILED", {
                **payload, "error_type": type(exc).__name__, "error": str(exc)[:800],
                "diagnosis": "TAB_CREATION_OR_NAVIGATION_FAILED"}, severity="WARNING")
            return False
        return True
