import hashlib
import json
import time

try:
    from playwright.sync_api import Error as PlaywrightError
except Exception:
    PlaywrightError = Exception


class PlayerObserver:
    """Poll every attached page/frame for media, player signatures and tab visibility."""

    SCRIPT = r"""
() => {
  const safe=(fn,fallback=null)=>{try{return fn();}catch(_){return fallback;}};
  const rectOf=el=>safe(()=>{const r=el.getBoundingClientRect();return {x:Math.round(r.x),y:Math.round(r.y),width:Math.round(r.width),height:Math.round(r.height)};},null);
  // querySelectorAll() does not cross open Shadow DOM boundaries. Walk each
  // accessible open shadow root so custom-element players are not silently missed.
  const deepQuery=(selector)=>{
    const found=[], seen=new Set(), roots=[document];
    while(roots.length){
      const root=roots.shift();
      if(!root || seen.has(root)) continue;
      seen.add(root);
      safe(()=>root.querySelectorAll(selector),[]).forEach(el=>found.push(el));
      safe(()=>root.querySelectorAll('*'),[]).forEach(el=>{
        if(el.shadowRoot) roots.push(el.shadowRoot);
      });
    }
    return found;
  };
  const playerRules = [
    ['DPlayer', '.dplayer, [class*="dplayer"]'],
    ['Video.js', '.video-js, [class*="videojs"]'],
    ['JW Player', '.jwplayer, [id*="jwplayer"]'],
    ['Plyr', '.plyr, [class*="plyr"]'],
    ['ArtPlayer', '.artplayer-app, [class*="artplayer"]'],
    ['Shaka Player', '.shaka-video-container, [class*="shaka"]'],
    ['Clappr', '.clappr, [class*="clappr"]'],
    ['Flowplayer', '.flowplayer, [class*="flowplayer"]'],
    ['MediaElement.js', '.mejs__container, [class*="mejs"]'],
    ['Fluid Player', '.fluid_video_wrapper, [class*="fluid_video"], [class*="fluid-player"]'],
    ['Panda Player', '[class*="panda-player"]'],
    ['Tencent Player', '[class*="txp_player"]']
  ];
  const media=deepQuery('video, audio').map((el,index)=>{
    const buffered=safe(()=>Array.from({length:el.buffered.length},(_,i)=>[el.buffered.start(i),el.buffered.end(i)]),[]);
    const seekable=safe(()=>Array.from({length:el.seekable.length},(_,i)=>[el.seekable.start(i),el.seekable.end(i)]),[]);
    const rect=rectOf(el);
    const ancestors=safe(()=>{let n=el, out=[]; for(let i=0;n&&i<5;i++,n=n.parentElement){out.push({tag:n.tagName?.toLowerCase(),id:n.id||null,class_name:typeof n.className==='string'?n.className.slice(0,300):null});} return out;},[]);
    const context=ancestors.map(x=>(x.id||'')+' '+(x.class_name||'')).join(' ').toLowerCase();
    const adContext=/(^|[\s_-])(ad|ads|advert|advertisement|banner|sponsor|preroll|vast)([\s_-]|$)|doubleclick|googlesyndication|exoclick/.test(context);
    const previewContext=/preview|thumbnail|thumb|teaser/.test(context);
    const small=!!(rect && rect.width>0 && rect.height>0 && (rect.width<=400 || rect.height<=260));
    let role='UNKNOWN';
    if(adContext) role='AD_VIDEO';
    else if(previewContext || (small && (el.duration===0 || (Number.isFinite(el.duration)&&el.duration<=60)))) role='PREVIEW';
    else if(rect && rect.width>=500 && rect.height>=280) role='MAIN_VIDEO_CANDIDATE';
    const sourceChildren=safe(()=>Array.from(el.querySelectorAll('source')).map(x=>({src:x.src||x.getAttribute('src'),type:x.type||null,media:x.media||null})),[]);
     return {index,tag:el.tagName.toLowerCase(),id:el.id||null,class_name:typeof el.className==='string'?el.className:null,source_children:sourceChildren,src_attribute:el.getAttribute('src'),current_src:el.currentSrc||null,src_object_present:!!el.srcObject,src_object_type:el.srcObject?.constructor?.name||null,media_keys_present:!!el.mediaKeys,currentTime:Number.isFinite(el.currentTime)?el.currentTime:null,playback_quality:safe(()=>{const q=el.getVideoPlaybackQuality();return {totalVideoFrames:q.totalVideoFrames,droppedVideoFrames:q.droppedVideoFrames,corruptedVideoFrames:q.corruptedVideoFrames};},null),duration:Number.isFinite(el.duration)?el.duration:null,paused:!!el.paused,ended:!!el.ended,seeking:!!el.seeking,readyState:el.readyState,networkState:el.networkState,src:el.currentSrc||el.src||null,poster:el.poster||null,error:el.error?{code:el.error.code,message:el.error.message||null}:null,buffered,seekable,playbackRate:safe(()=>el.playbackRate,null),defaultPlaybackRate:safe(()=>el.defaultPlaybackRate,null),videoWidth:safe(()=>el.videoWidth,null),videoHeight:safe(()=>el.videoHeight,null),volume:safe(()=>el.volume,null),muted:!!el.muted,autoplay:!!el.autoplay,controls:!!el.controls,crossOrigin:safe(()=>el.crossOrigin,null),rect,ancestors,media_role:role};
  });
  const wrappers=[];
  for(const [name,selector] of playerRules){
    const nodes=deepQuery(selector).slice(0,100);
    for(const node of nodes){
      const rect=rectOf(node);
      wrappers.push({name,selector,id:node.id||null,class_name:typeof node.className==='string'?node.className.slice(0,500):null,visible:!!(rect&&rect.width>0&&rect.height>0),width:rect?rect.width:null,height:rect?rect.height:null});
    }
  }
  const globals=[];
  const checks=[['DPlayer',()=>typeof window.DPlayer!=='undefined'],['Hls.js',()=>typeof window.Hls!=='undefined'],['Video.js',()=>typeof window.videojs!=='undefined'],['JW Player',()=>typeof window.jwplayer!=='undefined'],['Plyr',()=>typeof window.Plyr!=='undefined'],['ArtPlayer',()=>typeof window.Artplayer!=='undefined'],['Shaka Player',()=>!!(window.shaka&&window.shaka.Player)],['Clappr',()=>typeof window.Clappr!=='undefined'],['Flowplayer',()=>typeof window.flowplayer!=='undefined'],['MediaElement.js',()=>typeof window.MediaElementPlayer!=='undefined'],['Fluid Player',()=>typeof window.fluidPlayer!=='undefined']];
  for(const [name,check] of checks) if(safe(check,false)) globals.push(name);
  const scripts=safe(()=>Array.from(document.scripts).map(s=>s.src).filter(Boolean),[]);
  const playerScripts=scripts.filter(src=>/dplayer|hls(?:\.min)?\.js|video\.js|jwplayer|plyr|artplayer|shaka|clappr|flowplayer|mediaelement|fluidplayer/i.test(src));
  const iframes=safe(()=>deepQuery('iframe').map((el,index)=>({index,src:el.src||null,title:el.title||null,id:el.id||null,name:el.name||null,width:el.width||null,height:el.height||null,rect:rectOf(el)})),[]);
  const thumbnailAssets=safe(()=>{const nodes=deepQuery('img, picture source').slice(0,300).map((el,index)=>({el,index,tag:el.tagName.toLowerCase(),src:el.currentSrc||el.src||el.srcset||el.getAttribute('data-src')||el.getAttribute('data-original')||null,width:el.naturalWidth||el.width||null,height:el.naturalHeight||el.height||null,alt:el.alt||null,title:el.title||null}));const bgNodes=deepQuery('*').filter(el=>{const bg=safe(()=>getComputedStyle(el).backgroundImage,'');return bg&&bg!=='none'&&/(url\()/i.test(bg)&&/(sprite|storyboard|thumb|preview|seek|timeline)/i.test((el.id||'')+' '+(typeof el.className==='string'?el.className:'')+' '+bg);}).slice(0,100);for(const el of bgNodes){const bg=safe(()=>getComputedStyle(el).backgroundImage,'');const urls=[...bg.matchAll(/url\(["']?([^"')]+)["']?\)/g)].map(m=>m[1]);for(const src of urls)nodes.push({el,index:nodes.length,tag:'css-background',src,width:null,height:null,alt:null,title:null});}return nodes.map(x=>{const el=x.el;const r=rectOf(el);let n=el,ctx=[];for(let i=0;n&&i<5;i++,n=n.parentElement)ctx.push(((n.id||'')+' '+(typeof n.className==='string'?n.className:'')).slice(0,180));const c=ctx.join(' ').toLowerCase();let role='IMAGE_UNKNOWN';if(/storyboard|sprite|vtt|thumbnails?/.test(c+' '+(x.src||'').toLowerCase()))role='STORYBOARD_IMAGE';else if(/poster|cover|player-thumb/.test(c))role='POSTER_THUMBNAIL';else if(/ad|advert|banner|sponsor/.test(c))role='AD_IMAGE';else if(/preview|seek|timeline|progress|tooltip/.test(c))role='SEEK_PREVIEW';return {index:x.index,tag:x.tag,src:x.src,alt:x.alt,title:x.title,width:x.width,height:x.height,rect:r,context:ctx,thumbnail_role_hint:role};});const posters=media.filter(m=>m.poster).map((m,index)=>({index,tag:'video-poster',src:m.poster,width:m.videoWidth||null,height:m.videoHeight||null,thumbnail_role_hint:'POSTER_THUMBNAIL',media_index:m.index}));return imageRows.concat(posters);},[]);
  const textTracks=safe(()=>deepQuery('track').map((el,index)=>({index,src:el.src||el.getAttribute('src'),kind:el.kind||null,label:el.label||null,srclang:el.srclang||null,default:!!el.default})),[]);
  const adUi=safe(()=>deepQuery('button,[role="button"],input[type="button"],a').slice(0,500).map((el,index)=>{const text=((el.innerText||el.textContent||el.getAttribute('aria-label')||el.title||'').trim()).slice(0,120);const c=((el.id||'')+' '+(typeof el.className==='string'?el.className:'')+' '+text+' '+(el.getAttribute('aria-label')||'')).toLowerCase();if(!/(skip|건너뛰|광고|advert|ad[-_ ]|countdown|continue|watch)/.test(c))return null;const r=rectOf(el);return {index,text,aria_label:el.getAttribute('aria-label'),id:el.id||null,class_name:typeof el.className==='string'?el.className.slice(0,250):null,disabled:!!el.disabled,aria_disabled:el.getAttribute('aria-disabled'),visible:!!(r&&r.width>0&&r.height>0),rect:r,ad_ui_hint:/ad|advert|광고/.test(c),skip_ui_hint:/skip|건너뛰/.test(c)};}).filter(Boolean),[]);
  const shadowRootCount=deepQuery('*').filter(el=>!!el.shadowRoot).length;
   return {url:location.href,title:document.title,ready_state:document.readyState,visibility_state:document.visibilityState,has_focus:safe(()=>document.hasFocus(),null),media,wrappers,detected_globals:globals,player_scripts:playerScripts.slice(0,100),iframes,thumbnail_assets:thumbnailAssets,text_tracks:textTracks,ad_ui_elements:adUi,shadow_root_count:shadowRootCount};
}
"""

    def __init__(self, manager, timeline, config):
        self.manager = manager
        self.timeline = timeline
        self.interval = max(0.25, float(config.get("poll_player_state_seconds", 1.0)))
        self._running = False
        self._next_poll = 0.0
        self._last_observations = {}
        self._last_states = {}
        self._page_visibility = {}
        self._page_focus = {}

    def start(self):
        self._running = True
        self._next_poll = 0.0

    def poll(self):
        if not self._running:
            return
        now = time.monotonic()
        if now < self._next_poll:
            return
        self._next_poll = now + self.interval

        for page in self.manager.pages():
            try:
                if page.is_closed():
                    continue
                frames = list(page.frames)
            except Exception as exc:
                self.timeline.emit(
                    "PLAYER_PAGE_ENUMERATION_ERROR",
                    {"error_type": type(exc).__name__, "error": str(exc)},
                    severity="DEBUG",
                )
                continue

            page_id = self.manager._page_id(page)
            for frame in frames:
                try:
                    if page.is_closed():
                        continue

                    # A frame can be detached/navigated between enumeration and
                    # evaluate(). Treat this as a transient observation miss,
                    # not as a collector failure.
                    result = frame.evaluate(self.SCRIPT)
                    if not result:
                        continue

                    frame_id = self.manager._frame_id(frame)
                    frame_url = result.get("url") or self._safe_frame_url(frame)
                    page_url = self._safe_page_url(page)
                    visibility = result.get("visibility_state")
                    focus = result.get("has_focus")

                    if visibility is not None and self._page_visibility.get(page_id) != visibility:
                        initial = page_id not in self._page_visibility
                        self.timeline.emit(
                            "PAGE_VISIBILITY_OBSERVED" if initial else "PAGE_VISIBILITY_CHANGED",
                            {
                                "page_id": page_id,
                                "page_url": page_url,
                                "visibility_state": visibility,
                                "is_hidden": visibility == "hidden",
                                "initial": initial,
                            },
                        )
                        self._page_visibility[page_id] = visibility

                    if focus is not None and self._page_focus.get(page_id) != focus:
                        initial = page_id not in self._page_focus
                        self.timeline.emit(
                            "PAGE_FOCUS_OBSERVED" if initial else "PAGE_FOCUS_CHANGED",
                            {
                                "page_id": page_id,
                                "page_url": page_url,
                                "has_focus": focus,
                                "initial": initial,
                            },
                        )
                        self._page_focus[page_id] = focus

                    wrappers = result.get("wrappers") or []
                    globals_found = result.get("detected_globals") or []
                    scripts = result.get("player_scripts") or []
                    wrapper_names = [w.get("name") for w in wrappers if w.get("name")]
                    script_players = self._players_from_scripts(scripts)

                    # FIX: _players_from_scripts() returns a set. Never concatenate
                    # list + set. Normalize all player evidence to one set.
                    inferred = sorted(
                        set(globals_found)
                        .union(wrapper_names)
                        .union(script_players)
                    )

                    payload = {
                        "page_id": page_id,
                        "frame_id": frame_id,
                        "page_url": page_url,
                        "frame_url": frame_url,
                        "parent_frame_id": self._safe_parent_id(frame),
                        "parent_frame_url": self._safe_parent_url(frame),
                        "is_main_frame": self._is_main(frame),
                        "title": result.get("title"),
                        "ready_state": result.get("ready_state"),
                        "visibility_state": visibility,
                        "has_focus": focus,
                        "observable": bool(result.get("media") or wrappers or globals_found or scripts),
                        "media_elements": result.get("media", []),
                        "player_wrappers": wrappers,
                        "detected_player_globals": globals_found,
                        "detected_players": inferred,
                        "player_scripts": scripts,
                        "iframes": result.get("iframes", []),
                        "thumbnail_assets": result.get("thumbnail_assets", []),
                        "text_tracks": result.get("text_tracks", []),
                        "ad_ui_elements": result.get("ad_ui_elements", []),
                        "shadow_root_count": result.get("shadow_root_count", 0),
                    }

                    fingerprint = hashlib.sha1(
                        json.dumps(payload, sort_keys=True, ensure_ascii=False, default=str).encode()
                    ).hexdigest()
                    key = f"{page_id}:{frame_id}"

                    if self._last_observations.get(key) != fingerprint:
                        self.timeline.emit("PLAYER_OBSERVATION", payload)
                        self._last_observations[key] = fingerprint

                    for media_index, media in enumerate(payload["media_elements"]):
                        player_id = self._player_id(page_id, frame_id, media, media_index)
                        state = {
                            "player_id": player_id,
                            "media_index": media_index,
                            "tag": media.get("tag"),
                            "id": media.get("id"),
                            "src": media.get("src"),
                            "poster": media.get("poster"),
                            "currentTime": media.get("currentTime"),
                            "duration": media.get("duration"),
                            "paused": media.get("paused"),
                            "ended": media.get("ended"),
                            "seeking": media.get("seeking"),
                            "readyState": media.get("readyState"),
                            "networkState": media.get("networkState"),
                            "buffered": media.get("buffered"),
                            "seekable": media.get("seekable"),
                            "playbackRate": media.get("playbackRate"),
                            "videoWidth": media.get("videoWidth"),
                            "videoHeight": media.get("videoHeight"),
                            "volume": media.get("volume"),
                            "muted": media.get("muted"),
                            "media_role": media.get("media_role"),
                            "rect": media.get("rect"),
                            "ancestors": media.get("ancestors"),
                            "page_id": page_id,
                            "frame_id": frame_id,
                            "page_url": page_url,
                            "frame_url": frame_url,
                            "visibility_state": visibility,
                            "has_focus": focus,
                            "detected_players": inferred,
                        }
                        state_fp = hashlib.sha1(
                            json.dumps(state, sort_keys=True, ensure_ascii=False, default=str).encode()
                        ).hexdigest()

                        if self._last_states.get(player_id) != state_fp:
                            if media.get("ended"):
                                event_type = "PLAYER_ENDED"
                            elif media.get("seeking"):
                                event_type = "PLAYER_SEEKING"
                            elif not media.get("paused"):
                                event_type = "PLAYER_PLAYING"
                            else:
                                event_type = "PLAYER_STATE"
                            self.timeline.emit(event_type, state)
                            self._last_states[player_id] = state_fp

                    if not payload["media_elements"] and not payload["observable"]:
                        self.timeline.emit(
                            "PLAYER_STATE",
                            {
                                "page_id": page_id,
                                "frame_id": frame_id,
                                "page_url": page_url,
                                "frame_url": frame_url,
                                "observable": False,
                                "visibility_state": visibility,
                                "has_focus": focus,
                                "reason": "no native media element or recognized player signature in this frame",
                            },
                            severity="DEBUG",
                        )

                except Exception as exc:
                    # Navigation/detachment can destroy a frame's execution
                    # context between frame enumeration and evaluate(). This is
                    # expected transient behavior during navigation and should
                    # not be treated as a hard player failure.
                    error_text = str(exc)
                    transient = (
                        "Execution context was destroyed" in error_text
                        or "most likely because of a navigation" in error_text
                        or "Frame was detached" in error_text
                        or "Target page, context or browser has been closed" in error_text
                    )
                    event_type = "PLAYER_FRAME_NAVIGATION_SKIPPED" if transient else "PLAYER_FRAME_UNAVAILABLE"
                    severity = "DEBUG" if transient else "WARNING"
                    self.timeline.emit(
                        event_type,
                        {
                            "page_id": page_id,
                            "page_url": self._safe_page_url(page),
                            "frame_id": self.manager._frame_id(frame),
                            "frame_url": self._safe_frame_url(frame),
                            "error_type": type(exc).__name__,
                            "error": error_text,
                            "transient_navigation": transient,
                        },
                        severity=severity,
                    )

    @staticmethod
    def _players_from_scripts(scripts):
        found = set()
        for src in scripts:
            low = str(src).lower()
            for hint, name in (
                ("dplayer", "DPlayer"),
                ("hls", "Hls.js"),
                ("video.js", "Video.js"),
                ("jwplayer", "JW Player"),
                ("plyr", "Plyr"),
                ("artplayer", "ArtPlayer"),
                ("shaka", "Shaka Player"),
                ("clappr", "Clappr"),
                ("flowplayer", "Flowplayer"),
                ("mediaelement", "MediaElement.js"),
                ("fluidplayer", "Fluid Player"),
            ):
                if hint in low:
                    found.add(name)
        return found

    @staticmethod
    def _player_id(page_id, frame_id, media, media_index=0):
        # Include the per-frame media index: two video elements often share
        # the same tag/class and must not collapse into one synthetic player.
        basis = f"{page_id}|{frame_id}|{media_index}|{media.get('tag')}|{media.get('id')}|{media.get('class_name')}"
        return "player-" + hashlib.sha1(basis.encode("utf-8", "replace")).hexdigest()[:16]

    def stop(self):
        self._running = False

    @staticmethod
    def _safe_page_url(page):
        try:
            return page.url
        except Exception:
            return None

    @staticmethod
    def _safe_frame_url(frame):
        try:
            return frame.url
        except Exception:
            return None

    @staticmethod
    def _safe_parent_url(frame):
        try:
            parent = frame.parent_frame
            return parent.url if parent else None
        except Exception:
            return None

    def _safe_parent_id(self, frame):
        try:
            parent = frame.parent_frame
            return self.manager._frame_id(parent) if parent else None
        except Exception:
            return None

    @staticmethod
    def _is_main(frame):
        try:
            return frame.parent_frame is None
        except Exception:
            return None
