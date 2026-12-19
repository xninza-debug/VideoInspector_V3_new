"""Conservative static DASH downloader.

Downloads explicitly described, unencrypted HTTP(S) initialization/media segments.
It does not obtain credentials, decrypt, or bypass DRM. Audio/video tracks are
saved separately unless a local ffmpeg executable is available for muxing.
"""
from __future__ import annotations
import json, re, shutil, subprocess, time, urllib.request, urllib.error
from pathlib import Path
from urllib.parse import urljoin
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from segment_assembler import assemble_ordered_segments
_RUNTIME_CANCEL_CHECKER = None
_RUNTIME_CANCEL_REQUESTER = None

class DownloadCancelled(Exception):
    pass

def set_runtime_cancel_checker(checker):
    global _RUNTIME_CANCEL_CHECKER
    _RUNTIME_CANCEL_CHECKER = checker

def set_runtime_cancel_requester(requester):
    global _RUNTIME_CANCEL_REQUESTER
    _RUNTIME_CANCEL_REQUESTER = requester

def _request_cancel():
    if callable(_RUNTIME_CANCEL_REQUESTER):
        _RUNTIME_CANCEL_REQUESTER()

def _check_cancelled():
    if callable(_RUNTIME_CANCEL_CHECKER) and _RUNTIME_CANCEL_CHECKER():
        raise DownloadCancelled("사용자가 DASH 다운로드 중단을 요청했습니다.")


MAX_SEGMENTS = 12000
MAX_RESOURCE_BYTES = 4 * 1024 * 1024 * 1024
CHUNK = 1024 * 1024
PARALLEL = 8


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def _child(node, name):
    return next((x for x in list(node) if _local(x.tag) == name), None)


def _txt(node):
    return node.text.strip() if node is not None and node.text else None


def _request(url, timeout=60, observed=None):
    observed = observed if isinstance(observed, dict) else {}
    headers = {
        "User-Agent": observed.get("user_agent") or "VideoInspector-V3/43 (authorized media retrieval)",
        "Accept": observed.get("accept") or "*/*",
    }
    # Reuse only non-secret headers actually observed in the browser request context.
    for source_key, header_key in (("referer", "Referer"), ("origin", "Origin")):
        value = observed.get(source_key)
        if isinstance(value, str) and value.startswith(("http://", "https://")):
            headers[header_key] = value
    req = urllib.request.Request(url, headers=headers)
    return urllib.request.urlopen(req, timeout=min(timeout, 12))


def _fetch_text(url, observed=None):
    with _request(url, observed=observed) as response:
        if response.getcode() != 200:
            raise RuntimeError(f"MPD HTTP {response.getcode()}")
        raw = response.read(4 * 1024 * 1024 + 1)
    if len(raw) > 4 * 1024 * 1024:
        raise RuntimeError("MPD exceeds 4 MiB")
    return raw.decode("utf-8-sig", "replace")


def _template_value(template, rep, number=None, timestamp=None):
    values = {
        "RepresentationID": str(rep.get("id") or ""),
        "Bandwidth": str(rep.get("bandwidth") or ""),
        "Number": str(number if number is not None else ""),
        "Time": str(timestamp if timestamp is not None else ""),
    }
    # DASH template escapes $$ as a literal dollar.
    token = "\0DOLLAR\0"
    template = template.replace("$$", token)
    pattern = re.compile(r"\$(RepresentationID|Bandwidth|Number|Time)(%0(\d+)d)?\$")
    def repl(match):
        value = values[match.group(1)]
        width = int(match.group(3)) if match.group(3) else 0
        return value.zfill(width) if width else value
    return pattern.sub(repl, template).replace(token, "$")


def _duration_seconds(value):
    if not value:
        return None
    m = re.fullmatch(r"PT(?:(\d+(?:\.\d+)?)H)?(?:(\d+(?:\.\d+)?)M)?(?:(\d+(?:\.\d+)?)S)?", value)
    if not m:
        return None
    h, minute, sec = (float(x or 0) for x in m.groups())
    return h * 3600 + minute * 60 + sec


def _inherit(parent, child, name):
    return _child(child, name) or _child(parent, name)


def _track_role(adaptation_set, representations):
    """Return the media role using MPD contentType/mimeType inheritance."""
    content_type = (adaptation_set.attrib.get("contentType") or "").lower()
    if content_type in ("audio", "video", "text", "image"):
        return content_type
    mime = (adaptation_set.attrib.get("mimeType") or "").lower()
    if not mime:
        mime = next((x.attrib.get("mimeType", "").lower()
                     for x in representations if x.attrib.get("mimeType")), "")
    if mime.startswith("video/"):
        return "video"
    if mime.startswith("audio/"):
        return "audio"
    return "unknown"


def _build_track_segments(rep, aset, period, mpd_root, manifest_url, period_duration):
    # Resolve BaseURL at MPD -> Period -> AdaptationSet -> Representation.
    base = manifest_url
    for node in (mpd_root, period, aset, rep):
        b = _child(node, "BaseURL")
        if _txt(b):
            base = urljoin(base, _txt(b))
    # SegmentTemplate attributes inherit from MPD -> Period -> AdaptationSet
    # -> Representation. Merge parent attributes with child overrides.
    template_nodes = [n for n in (mpd_root, period, aset, rep)
                      if _child(n, "SegmentTemplate") is not None]
    template = _child(template_nodes[-1], "SegmentTemplate") if template_nodes else None
    seglist_nodes = [n for n in (mpd_root, period, aset, rep)
                     if _child(n, "SegmentList") is not None]
    seglist = _child(seglist_nodes[-1], "SegmentList") if seglist_nodes else None
    if template is not None:
        attrs = {}
        timeline = None
        for node in template_nodes:
            current = _child(node, "SegmentTemplate")
            attrs.update(current.attrib)
            current_timeline = _child(current, "SegmentTimeline")
            if current_timeline is not None:
                timeline = current_timeline
        init = attrs.get("initialization")
        initialization = urljoin(base, _template_value(init, rep)) if init else None
        media = attrs.get("media")
        if not media:
            raise RuntimeError("DASH SegmentTemplate has no media template")
        start_number = int(attrs.get("startNumber", "1"))
        timescale = int(attrs.get("timescale", "1") or 1)
        entries = []
        if timeline is not None:
            current_time = 0
            for snode in list(timeline):
                if _local(snode.tag) != "S":
                    continue
                d = int(snode.attrib.get("d", "0"))
                if d <= 0:
                    continue
                t = int(snode.attrib.get("t", current_time))
                repeat = int(snode.attrib.get("r", "0"))
                if repeat < 0:
                    next_s = next((x for x in list(timeline)[list(timeline).index(snode)+1:] if _local(x.tag)=="S" and x.attrib.get("t")), None)
                    if next_s is not None:
                        repeat = max(0, (int(next_s.attrib["t"]) - t) // d - 1)
                    elif period_duration:
                        max_time = int(period_duration * timescale)
                        repeat = max(0, (max_time - t + d - 1)//d - 1)
                    else:
                        raise RuntimeError("Unbounded SegmentTimeline r=-1 without finite Period duration")
                for k in range(repeat + 1):
                    entries.append((start_number + len(entries), t + k*d))
                    if len(entries) > MAX_SEGMENTS:
                        raise RuntimeError("DASH segment count exceeds safety limit")
                current_time = t + (repeat + 1)*d
        elif attrs.get("duration"):
            duration = int(attrs["duration"])
            if not period_duration:
                raise RuntimeError("Duration-based SegmentTemplate requires finite Period duration")
            count = min(MAX_SEGMENTS + 1, (int(period_duration * timescale) + duration - 1)//duration)
            entries = [(start_number+i, i*duration) for i in range(count)]
        else:
            raise RuntimeError("SegmentTemplate has neither SegmentTimeline nor duration")
        urls = [urljoin(base, _template_value(media, rep, n, t)) for n,t in entries]
        return initialization, urls, "SegmentTemplate"
    if seglist is not None:
        init_node = _child(seglist, "Initialization")
        initialization = urljoin(base, init_node.attrib["sourceURL"]) if init_node is not None and init_node.attrib.get("sourceURL") else None
        urls = [urljoin(base, x.attrib["media"]) for x in list(seglist) if _local(x.tag)=="SegmentURL" and x.attrib.get("media")]
        if len(urls) > MAX_SEGMENTS:
            raise RuntimeError("DASH SegmentList exceeds safety limit")
        return initialization, urls, "SegmentList"
    # A single BaseURL may be a complete file, but only use it when no segment
    # addressing was declared and it resolves to a concrete non-MPD resource.
    if base != manifest_url:
        return None, [base], "BaseURL-single-resource"
    raise RuntimeError("Unsupported DASH addressing mode (SegmentBase/index ranges are not implemented)")


def _download_one(url, path, observed=None):
    last = None
    for attempt in range(3):
        _check_cancelled()
        try:
            with _request(url, timeout=12, observed=observed) as response:
                status = response.getcode()
                if status not in (200, 206):
                    raise RuntimeError(f"resource HTTP {status}")
                total = 0
                tmp = path.with_suffix(path.suffix + ".part")
                with tmp.open("wb") as out:
                    while True:
                        _check_cancelled()
                        block = response.read(CHUNK)
                        if not block:
                            break
                        total += len(block)
                        if total > MAX_RESOURCE_BYTES:
                            raise RuntimeError("resource exceeds 4 GiB")
                        out.write(block)
                if total <= 0:
                    raise RuntimeError("empty resource")
                tmp.replace(path)
                return total
        except urllib.error.HTTPError as exc:
            last = exc
            if exc.code not in (500, 502, 503, 504) or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError, OSError, RuntimeError) as exc:
            last = exc
            if attempt == 2:
                raise
        wait_until = time.monotonic() + (0.5 * (2 ** attempt))
        while time.monotonic() < wait_until:
            _check_cancelled()
            time.sleep(0.1)
    raise last


def download_dash(manifest_url, candidate_id, output_dir, output_basename, source_metadata=None):
    started = time.perf_counter()
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    result = {
        "schema": "VideoInspector V3 DASH download v43",
        "manifest_url": manifest_url,
        "source": source_metadata or {},
        "policy": {"credential_values_persisted": False, "cookie_sent": False,
                   "authorization_sent": False, "drm_bypass": False, "decryption": False},
        "result": {"status": "DOWNLOAD_FAILED", "tracks_total": 0, "tracks_downloaded": 0,
                   "segments_total": 0, "segments_downloaded": 0, "bytes": 0,
                   "output_path": [], "track_results": [], "error": None,
                   "whole_file_playback_tested": False}
    }
    observed_context = (source_metadata or {}).get("request_context") or {}
    tmp_root = folder / "dash_segments_tmp"
    tmp_root.mkdir(exist_ok=True)
    try:
        text = _fetch_text(manifest_url, observed_context)
        root = ET.fromstring(text)
        if root.attrib.get("type", "static").lower() != "static":
            result["result"]["status"] = "DASH_DYNAMIC_MANIFEST_UNSUPPORTED"
            raise RuntimeError("Dynamic/live MPD is not treated as a complete downloadable asset")
        protections = [dict(x.attrib) for x in root.iter() if _local(x.tag)=="ContentProtection"]
        if protections:
            result["result"]["status"] = "DASH_CONTENT_PROTECTION_INDICATED"
            result["result"]["protection"] = protections
            raise RuntimeError("MPD declares ContentProtection. No key/license retrieval or decryption is performed.")
        mpd_duration = _duration_seconds(root.attrib.get("mediaPresentationDuration"))
        periods = [x for x in list(root) if _local(x.tag)=="Period"]
        if not periods:
            raise RuntimeError("MPD contains no Period")
        tracks = []
        for pidx, period in enumerate(periods):
            period_duration = _duration_seconds(period.attrib.get("duration")) or mpd_duration
            for aset in (x for x in list(period) if _local(x.tag)=="AdaptationSet"):
                reps = [x for x in list(aset) if _local(x.tag)=="Representation"]
                if not reps:
                    continue
                role = _track_role(aset, reps)
                # Select highest bandwidth representation per adaptation set.
                rep = max(reps, key=lambda x: int(x.attrib.get("bandwidth","0") or 0))
                init_url, urls, mode = _build_track_segments(rep, aset, period, root, manifest_url, period_duration)
                tracks.append({"period":pidx, "role":role, "language":aset.attrib.get("lang"),
                               "representation_id":rep.attrib.get("id"), "bandwidth":rep.attrib.get("bandwidth"),
                               "initialization":init_url, "urls":urls, "mode":mode})
        if not tracks:
            raise RuntimeError("No supported DASH audio/video Representation found")
        result["result"]["tracks_total"] = len(tracks)
        result["result"]["segments_total"] = sum(len(t["urls"]) + bool(t["initialization"]) for t in tracks)
        for tidx, track in enumerate(tracks, 1):
            track_dir = tmp_root / f"track_{tidx:02d}"
            track_dir.mkdir(parents=True, exist_ok=True)
            resources = []
            if track["initialization"]:
                resources.append(("init", track["initialization"]))
            resources.extend((f"segment_{i:05d}", url) for i,url in enumerate(track["urls"],1))
            paths = [track_dir / f"{name}.bin" for name,_ in resources]
            sizes = {}
            pool = ThreadPoolExecutor(max_workers=min(PARALLEL, len(resources) or 1))
            futures = {pool.submit(_download_one, url, paths[i], observed_context): i
                       for i,(_,url) in enumerate(resources)}
            try:
                for future in as_completed(futures):
                    _check_cancelled()
                    i = futures[future]
                    sizes[i] = future.result()
                    result["result"]["segments_downloaded"] += 1
                    result["result"]["bytes"] += sizes[i]
            except KeyboardInterrupt:
                _request_cancel()
                for future in futures: future.cancel()
                raise DownloadCancelled("Ctrl+C 사용자 중단")
            finally:
                pool.shutdown(wait=True, cancel_futures=True)
            assembled = folder / f"{output_basename}_{track['role']}_{tidx:02d}.mp4"
            print(f"[MERGING] DASH {assembled.name} | {len(paths)} resources")
            assembly = assemble_ordered_segments(paths, assembled, CHUNK, _check_cancelled)
            # Verify common ISO-BMFF/fMP4 box signatures where applicable.
            head = assembled.read_bytes()[:128]
            signature = (b"ftyp" in head[:64] or b"moof" in head[:96] or b"styp" in head[:96])
            track_result = {"role":track["role"], "representation_id":track["representation_id"],
                            "bandwidth":track["bandwidth"], "addressing":track["mode"],
                            "initialization_included": bool(track["initialization"]),
                            "segments":len(track["urls"]), "resources_assembled":len(paths),
                            "bytes":assembled.stat().st_size,
                            "output_path":str(assembled), "iso_bmff_signature_observed":signature,
                            "assembly": assembly}
            result["result"]["track_results"].append(track_result)
            result["result"]["output_path"].append(str(assembled))
            result["result"]["tracks_downloaded"] += 1
        video = [x for x in result["result"]["track_results"] if x["role"]=="video"]
        audio = [x for x in result["result"]["track_results"] if x["role"]=="audio"]
        if not video:
            result["result"]["status"] = "DASH_AUDIO_ONLY_OR_VIDEO_TRACK_UNCONFIRMED"
        elif audio:
            ffmpeg = shutil.which("ffmpeg")
            if ffmpeg and len(video)==1 and len(audio)==1:
                muxed = folder / f"{output_basename}.mp4"
                cmd = [ffmpeg, "-y", "-i", video[0]["output_path"], "-i", audio[0]["output_path"],
                       "-c", "copy", str(muxed)]
                proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                try:
                    while proc.poll() is None:
                        _check_cancelled()
                        time.sleep(0.2)
                except (DownloadCancelled, KeyboardInterrupt):
                    _request_cancel()
                    proc.terminate()
                    try: proc.wait(timeout=3)
                    except subprocess.TimeoutExpired: proc.kill(); proc.wait()
                    raise DownloadCancelled("FFmpeg 병합 중 사용자 중단")
                if proc.returncode == 0 and muxed.exists() and muxed.stat().st_size > 0:
                    result["result"]["output_path"].append(str(muxed))
                    result["result"]["status"] = "DOWNLOAD_SUCCESS"
                    result["result"]["mux_status"] = "FFMPEG_COPY_MUX_COMPLETED_PLAYBACK_NOT_TESTED"
                    result["result"]["mux_output_bytes"] = muxed.stat().st_size
                    result["result"]["playback_verified"] = False
                else:
                    result["result"]["status"] = "DASH_TRACKS_DOWNLOADED_NOT_MUXED"
                    result["result"]["mux_error"] = f"FFmpeg exited with code {proc.returncode}; diagnostic output suppressed to avoid pipe stalls."
            else:
                result["result"]["status"] = "DASH_TRACKS_DOWNLOADED_NOT_MUXED"
                result["result"]["mux_status"] = "FFMPEG_NOT_AVAILABLE_OR_MULTIPLE_TRACKS"
        else:
            result["result"]["status"] = "DOWNLOAD_SUCCESS" if video[0]["iso_bmff_signature_observed"] else "DOWNLOADED_VALIDATION_UNCONFIRMED"
        result["result"]["validation"] = "Tracks saved and byte counts checked; playback not tested."
    except KeyboardInterrupt:
        _request_cancel()
        result["result"]["status"] = "CANCELLED"
        result["result"]["error"] = "Ctrl+C 사용자 중단"
    except DownloadCancelled as exc:
        result["result"]["status"] = "CANCELLED"
        result["result"]["error"] = str(exc)
    except Exception as exc:
        result["result"]["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        result["result"]["elapsed_seconds"] = round(time.perf_counter()-started, 3)
        (folder / "download_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result
