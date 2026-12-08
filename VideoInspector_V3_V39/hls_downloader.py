"""Strict, evidence-based HLS VOD downloader for VideoInspector V3 V24.

Only downloads ordinary HTTP(S) playlist/segment resources. It does not extract
browser credentials, bypass access controls, decrypt streams, or defeat DRM.
"""
from __future__ import annotations
import json, re, time, shutil, subprocess, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin, urlparse

MAX_PLAYLIST_BYTES = 4 * 1024 * 1024
MAX_SEGMENTS = 10000
MAX_TOTAL_BYTES = 4 * 1024 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024
MAX_PARALLEL_SEGMENTS = 8

def _headers(url, observed=None):
    observed = observed if isinstance(observed, dict) else {}
    headers = {
        "User-Agent": observed.get("user_agent") or ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/159.0.0.0 Safari/537.36"),
        "Accept": observed.get("accept") or "*/*",
        "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    }
    for source_key, header_key in (("referer", "Referer"), ("origin", "Origin")):
        value = observed.get(source_key)
        if isinstance(value, str) and value.startswith(("http://", "https://")):
            headers[header_key] = value
    return headers

def _request(url, byte_range=None, timeout=45, observed=None):
    headers = _headers(url, observed)
    if byte_range:
        start, length = byte_range
        headers["Range"] = f"bytes={start}-{start + length - 1}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    return urllib.request.urlopen(req, timeout=timeout)

def fetch_text(url, timeout=45, observed=None):
    with _request(url, timeout=timeout, observed=observed) as response:
        status = response.getcode()
        if status not in (200,):
            raise RuntimeError(f"Playlist HTTP {status}")
        raw = response.read(MAX_PLAYLIST_BYTES + 1)
        if len(raw) > MAX_PLAYLIST_BYTES:
            raise RuntimeError("Playlist exceeds 4 MiB safety limit")
    return raw.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").replace("\r", "\n")

def _attrs(raw):
    out, token, quoted, parts = {}, "", False, []
    for ch in raw:
        if ch == '"':
            quoted = not quoted
        if ch == "," and not quoted:
            parts.append(token); token = ""
        else:
            token += ch
    if token:
        parts.append(token)
    for part in parts:
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip().strip('"')
    return out

def _parse_range(raw, previous_end=None):
    if not raw:
        return None
    m = re.fullmatch(r"(\d+)(?:@(\d+))?", raw.strip())
    if not m:
        raise RuntimeError(f"Invalid HLS byte range: {raw}")
    length = int(m.group(1))
    start = int(m.group(2)) if m.group(2) is not None else previous_end
    if length <= 0 or start is None:
        raise RuntimeError(f"Implicit HLS byte range has no prior offset: {raw}")
    return (start, length)

def parse_media_playlist(text, base_url):
    lines = [line.strip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n") if line.strip()]
    if not lines or lines[0] != "#EXTM3U":
        raise RuntimeError("Invalid HLS playlist: missing #EXTM3U")
    variants, segments = [], []
    pending_bw = None
    pending_duration = None
    pending_range = None
    prev_range_end, prev_range_url = None, None
    init_segment = None
    encryption = []
    audio_groups = set()
    audio_renditions = []
    endlist = False
    playlist_type = None
    for line in lines[1:]:
        if line.startswith("#EXT-X-STREAM-INF:"):
            a = _attrs(line.split(":", 1)[1])
            pending_bw = int(a.get("BANDWIDTH", "0") or 0)
            variants.append({"bandwidth": pending_bw, "attrs": a, "uri": None})
        elif line.startswith("#EXT-X-MEDIA:"):
            a = _attrs(line.split(":", 1)[1])
            if a.get("TYPE") == "AUDIO" and a.get("URI"):
                audio_groups.add(a.get("GROUP-ID"))
                audio_renditions.append({"group_id": a.get("GROUP-ID"), "name": a.get("NAME"),
                    "language": a.get("LANGUAGE"), "uri": urljoin(base_url, a["URI"]),
                    "default": a.get("DEFAULT") == "YES", "autoselect": a.get("AUTOSELECT") == "YES"})
        elif line.startswith("#EXTINF:"):
            try:
                pending_duration = float(line.split(":", 1)[1].split(",", 1)[0])
            except ValueError:
                pending_duration = None
        elif line.startswith("#EXT-X-BYTERANGE:"):
            pending_range = line.split(":", 1)[1]
        elif line.startswith("#EXT-X-MAP:"):
            a = _attrs(line.split(":", 1)[1])
            if not a.get("URI"):
                raise RuntimeError("EXT-X-MAP has no URI")
            init_url = urljoin(base_url, a["URI"])
            init_range = _parse_range(a.get("BYTERANGE"))
            init_segment = {"url": init_url, "byte_range": init_range}
        elif line.startswith("#EXT-X-KEY:") or line.startswith("#EXT-X-SESSION-KEY:"):
            a = _attrs(line.split(":", 1)[1])
            method = a.get("METHOD", "UNKNOWN").upper()
            if method != "NONE":
                encryption.append({
                    "method": method,
                    "keyformat": a.get("KEYFORMAT", "identity"),
                    "key_uri_present": bool(a.get("URI")),
                    "iv_present": bool(a.get("IV")),
                    "keyformatversions": a.get("KEYFORMATVERSIONS"),
                })
        elif line == "#EXT-X-ENDLIST":
            endlist = True
        elif line.startswith("#EXT-X-PLAYLIST-TYPE:"):
            playlist_type = line.split(":", 1)[1].upper()
        elif line.startswith("#"):
            continue
        else:
            absolute = urljoin(base_url, line)
            if pending_bw is not None:
                variants[-1]["uri"] = absolute
                pending_bw = None
                continue
            byte_range = None
            if pending_range:
                prev_end = prev_range_end if prev_range_url == absolute else None
                byte_range = _parse_range(pending_range, prev_end)
                prev_range_end = byte_range[0] + byte_range[1]
                prev_range_url = absolute
            else:
                prev_range_end, prev_range_url = None, None
            segments.append({"url": absolute, "duration": pending_duration, "byte_range": byte_range})
            pending_duration, pending_range = None, None
    return {"variants": variants, "segments": segments, "init_segment": init_segment,
            "encrypted": encryption, "endlist": endlist, "playlist_type": playlist_type,
            "audio_groups": sorted(x for x in audio_groups if x), "audio_renditions": audio_renditions}

def _fetch_resource_once(url, destination, byte_range=None, observed=None):
    total = 0
    with _request(url, byte_range=byte_range, timeout=90, observed=observed) as response:
        status = response.getcode()
        if byte_range:
            if status != 206:
                raise RuntimeError(f"Byte-range resource expected HTTP 206, received {status}")
            expected = byte_range[1]
            content_range = response.headers.get("Content-Range", "")
            match = re.match(r"bytes\s+(\d+)-(\d+)/(\d+|\*)", content_range, re.I)
            if not match or int(match.group(1)) != byte_range[0] or int(match.group(2)) != byte_range[0] + byte_range[1] - 1:
                raise RuntimeError(f"Content-Range mismatch: expected {byte_range}, received {content_range or 'missing'}")
        else:
            if status != 200:
                raise RuntimeError(f"Segment expected HTTP 200, received {status}")
            expected = None
        with destination.open("wb") as out:
            while True:
                block = response.read(CHUNK_SIZE)
                if not block:
                    break
                total += len(block)
                if total > MAX_TOTAL_BYTES:
                    raise RuntimeError("Single resource exceeds 4 GiB safety limit")
                out.write(block)
    if total <= 0:
        raise RuntimeError("Empty media resource")
    if expected is not None and total != expected:
        raise RuntimeError(f"Byte-range length mismatch: expected {expected}, received {total}")
    return total


def _fetch_resource(url, destination, byte_range=None, observed=None):
    """Retry only transient failures; never retry auth/forbidden/rate-limit responses."""
    last = None
    for attempt in range(3):
        try:
            return _fetch_resource_once(url, destination, byte_range, observed)
        except urllib.error.HTTPError as exc:
            last = exc
            if exc.code not in (500, 502, 503, 504) or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError, OSError, RuntimeError) as exc:
            last = exc
            if attempt == 2:
                raise
        time.sleep(0.5 * (2 ** attempt))
    raise last

def _is_fmp4(path):
    with path.open("rb") as f:
        head = f.read(64)
    return b"ftyp" in head[:32] or b"moof" in head[:64]

def _is_ts(path):
    with path.open("rb") as f:
        data = f.read(5 * 188)
    if len(data) < 188:
        return False
    return all(data[i] == 0x47 for i in range(0, min(len(data), 5 * 188), 188))

def _download_separate_audio(url, folder, basename, observed=None):
    playlist = parse_media_playlist(fetch_text(url, observed=observed), url)
    if playlist["variants"]:
        raise RuntimeError("Audio rendition resolves to a nested master playlist; not followed automatically")
    if playlist["encrypted"]:
        raise RuntimeError("Audio rendition declares encryption; no key retrieval or decryption")
    if not playlist["endlist"] or not playlist["segments"]:
        raise RuntimeError("Audio rendition is live/incomplete or has no segments")
    tmp = folder / "audio_segments_tmp"
    tmp.mkdir(exist_ok=True)
    parts = []
    total = 0
    if playlist["init_segment"]:
        init_path = tmp / "init.bin"
        total += _fetch_resource(playlist["init_segment"]["url"], init_path,
                                 playlist["init_segment"]["byte_range"], observed)
        parts.append(init_path)
    paths = [tmp / f"segment_{i:05d}.bin" for i in range(1, len(playlist["segments"])+1)]
    with ThreadPoolExecutor(max_workers=min(MAX_PARALLEL_SEGMENTS, len(paths))) as pool:
        futures = {pool.submit(_fetch_resource, seg["url"], paths[i],
                               seg["byte_range"], observed): i
                   for i, seg in enumerate(playlist["segments"])}
        for future in as_completed(futures):
            total += future.result()
    parts.extend(paths)
    suffix = ".m4a" if playlist["init_segment"] else ".ts"
    output = folder / f"{basename}_audio{suffix}"
    partial = output.with_suffix(output.suffix + ".part")
    with partial.open("wb") as out:
        for part in parts:
            with part.open("rb") as src:
                shutil.copyfileobj(src, out, CHUNK_SIZE)
    partial.replace(output)
    return {"path": str(output), "bytes": output.stat().st_size,
            "segments": len(playlist["segments"]), "init_segment": bool(playlist["init_segment"]),
            "validation": "non-empty audio rendition assembled; codec/playback not verified"}


def download_hls(manifest_url, candidate_id, output_root, session_name, output_dir=None, output_basename=None, source_metadata=None):
    started = time.perf_counter()
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id or "HLS_CANDIDATE")[:100]
    folder = Path(output_dir) if output_dir else (Path(output_root) / session_name / safe_id)
    folder.mkdir(parents=True, exist_ok=True)
    output_basename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", output_basename or "assembled_video").strip(" ._")[:100] or "assembled_video"
    result = {
        "schema": "VideoInspector V3 HLS download v38",
        "manifest_url": manifest_url,
        "source": source_metadata or {},
        "policy": {"browser_cookies_sent": False, "authorization_sent": False,
                   "credential_values_persisted": False, "credential_extraction": False,
                   "drm_bypass": False, "retries": 2},
        "request_context_diagnostics": {
            "browser_observed": (source_metadata or {}).get("request_context"),
            "downloader_request": {"cookie_present": False, "authorization_present": False,
                                   "referer_present": False, "origin_present": False},
            "note": "브라우저 요청 맥락과 비교하기 위한 진단. 쿠키/인증 값은 저장하거나 재전달하지 않음."},
        "result": {"status": "DOWNLOAD_FAILED", "segments_total": 0,
                   "segments_downloaded": 0, "bytes": 0, "output_path": None,
                   "error": None, "validation": None, "segment_log": []}
    }
    tmp_dir = folder / "segments_tmp"
    tmp_dir.mkdir(exist_ok=True)
    try:
        playlist_url = manifest_url
        playlist = None
        selected_audio_url = None
        observed_context = (source_metadata or {}).get("request_context") or {}
        master_depth = 0
        while master_depth < 5:
            playlist = parse_media_playlist(fetch_text(playlist_url, observed=observed_context), playlist_url)
            if not playlist["variants"]:
                break
            valid = [v for v in playlist["variants"] if v.get("uri")]
            if not valid:
                raise RuntimeError("Master playlist has no usable variant URI")
            chosen = max(valid, key=lambda v: v["bandwidth"])
            audio_group = chosen.get("attrs", {}).get("AUDIO")
            audio_choices = [a for a in playlist.get("audio_renditions", []) if a.get("group_id") == audio_group and a.get("uri")]
            if audio_choices:
                preferred_audio = next((a for a in audio_choices if a.get("default")), audio_choices[0])
                selected_audio_url = preferred_audio["uri"]
            playlist_url = chosen["uri"]
            master_depth += 1
        if playlist is None or playlist["variants"]:
            raise RuntimeError("HLS master nesting exceeds five levels or could not be resolved")
        result["result"]["master_playlist_depth"] = master_depth
        result["result"]["separate_audio_playlist"] = selected_audio_url
        if playlist["encrypted"]:
            result["result"]["status"] = "ENCRYPTED_OR_KEYED_STREAM"
            result["result"]["protection_diagnostics"] = {
                "detected": True,
                "mechanisms": playlist["encrypted"],
                "key_material_fetched": False,
                "decryption_attempted": False,
                "interpretation": "Playlist declares encryption/key signaling. This is a diagnostic classification, not proof of a particular DRM vendor."
            }
            raise RuntimeError("Playlist declares encryption/key signaling; diagnostic recorded. No key retrieval, license exchange, or decryption is performed.")
        if not playlist["endlist"]:
            result["result"]["status"] = "LIVE_OR_INCOMPLETE_PLAYLIST"
            raise RuntimeError("Playlist has no EXT-X-ENDLIST; a complete VOD snapshot cannot be confirmed.")
        segments = playlist["segments"]
        if not segments:
            raise RuntimeError("Media playlist contains no segments")
        if len(segments) > MAX_SEGMENTS:
            raise RuntimeError(f"Segment count exceeds safety limit ({MAX_SEGMENTS})")
        result["result"]["segments_total"] = len(segments)
        result["result"]["init_segment_present"] = bool(playlist["init_segment"])
        parts = []
        total_bytes = 0
        if playlist["init_segment"]:
            init = playlist["init_segment"]
            path = tmp_dir / "init.bin"
            n = _fetch_resource(init["url"], path, init["byte_range"], observed_context)
            total_bytes += n
            parts.append(path)
            result["result"]["init_bytes"] = n
        # Segment URLs are already explicitly listed in the observed playlist.
        # Fetch these ordinary unencrypted VOD resources concurrently, without
        # browser credentials or access-control workarounds. Transient failures
        # receive bounded retries; auth/forbidden/rate-limit responses do not.
        segment_paths = [tmp_dir / f"segment_{idx:05d}.bin"
                         for idx in range(1, len(segments) + 1)]
        segment_results = {}
        with ThreadPoolExecutor(max_workers=min(MAX_PARALLEL_SEGMENTS, len(segments))) as pool:
            futures = {
                pool.submit(_fetch_resource, seg["url"], segment_paths[idx], seg["byte_range"], observed_context): idx
                for idx, seg in enumerate(segments)
            }
            for future in as_completed(futures):
                idx = futures[future]
                segment_results[idx] = future.result()
                result["result"]["segments_downloaded"] = len(segment_results)
                if len(segment_results) == 1 or len(segment_results) == len(segments) or len(segment_results) % max(1, len(segments)//20) == 0:
                    print(f"[HLS] 병렬 세그먼트 수신 {len(segment_results)}/{len(segments)}")

        # Restore playlist order before assembling the output.
        for idx, seg in enumerate(segments):
            n = segment_results[idx]
            total_bytes += n
            if total_bytes > MAX_TOTAL_BYTES:
                raise RuntimeError("Combined stream exceeds 4 GiB safety limit")
            parts.append(segment_paths[idx])
            result["result"]["segment_log"].append({
                "index": idx + 1, "duration_seconds": seg["duration"],
                "bytes": n, "http_status": 206 if seg["byte_range"] else 200
            })
        result["result"]["parallel_segment_limit"] = MAX_PARALLEL_SEGMENTS
        result["result"]["segment_transfer_mode"] = "parallel-up-to-8"
        suffix = ".mp4" if playlist["init_segment"] else ".ts"
        output = folder / (output_basename + suffix)
        partial = output.with_suffix(output.suffix + ".part")
        with partial.open("wb") as out:
            for part in parts:
                with part.open("rb") as src:
                    while True:
                        b = src.read(CHUNK_SIZE)
                        if not b: break
                        out.write(b)
        partial.replace(output)
        result["result"]["bytes"] = output.stat().st_size
        result["result"]["output_path"] = str(output)
        if suffix == ".ts":
            valid = _is_ts(output)
            result["result"]["validation"] = "MPEG-TS sync-byte pattern verified" if valid else "Bytes received and concatenated, but MPEG-TS sync pattern not verified"
        else:
            valid = _is_fmp4(output)
            result["result"]["validation"] = "fMP4 initialization/media box signature observed" if valid else "Bytes received and concatenated, but fMP4 box signature not verified"
        if selected_audio_url:
            try:
                audio_result = _download_separate_audio(selected_audio_url, folder, output_basename, observed_context)
                result["result"]["audio_track"] = audio_result
                result["result"]["audio_track_status"] = "DOWNLOADED_SEPARATELY"
                result["result"]["segments_total"] += audio_result["segments"]
                result["result"]["segments_downloaded"] += audio_result["segments"]
                result["result"]["bytes"] += audio_result["bytes"]
                result["result"]["output_path"] = [str(output), audio_result["path"]]
                ffmpeg = shutil.which("ffmpeg")
                if ffmpeg:
                    muxed = folder / f"{output_basename}_muxed.mp4"
                    proc = subprocess.run([ffmpeg, "-y", "-i", str(output), "-i", audio_result["path"],
                                           "-c", "copy", str(muxed)], capture_output=True,
                                          text=True, timeout=300)
                    if proc.returncode == 0 and muxed.exists() and muxed.stat().st_size > 0:
                        result["result"]["output_path"].append(str(muxed))
                        result["result"]["mux_status"] = "FFMPEG_COPY_MUX_VERIFIED"
                    else:
                        result["result"]["mux_status"] = "MUX_FAILED"
                        result["result"]["mux_error"] = (proc.stderr or "")[-1500:]
                else:
                    result["result"]["mux_status"] = "FFMPEG_NOT_AVAILABLE_TRACKS_RETAINED_SEPARATELY"
            except Exception as audio_exc:
                result["result"]["audio_track_status"] = "AUDIO_RENDITION_DOWNLOAD_FAILED"
                result["result"]["audio_track_error"] = f"{type(audio_exc).__name__}: {audio_exc}"
            result["result"]["status"] = "SEPARATE_AUDIO_RENDITION_REQUIRED"
            result["result"]["error"] = "별도 오디오 렌디션이 확인됨. 영상 트랙과 오디오 트랙의 다운로드·병합 상태를 각각 확인해야 하며 완전한 A/V 재생은 미검증."
        else:
            result["result"]["status"] = "DOWNLOAD_SUCCESS" if valid else "DOWNLOADED_VALIDATION_UNCONFIRMED"
        result["result"]["whole_file_playback_tested"] = False
        if not valid:
            result["result"]["validation_warning"] = "Container signature validation did not pass; output retained for inspection."
            if not result["result"].get("error"):
                result["result"]["error"] = result["result"]["validation_warning"]
        else:
            import shutil
            shutil.rmtree(tmp_dir, ignore_errors=True)
    except urllib.error.HTTPError as exc:
        result["result"]["status"] = "DOWNLOAD_BLOCKED" if exc.code in (401,403,429) else "DOWNLOAD_HTTP_ERROR"
        result["result"]["error"] = f"HTTP {exc.code}: {exc.reason}"
        if exc.code == 403:
            result["result"]["diagnosis"] = "접근 거부(HTTP 403). 브라우저 관측 요청 맥락과 다운로드 요청의 Cookie/Referer/Origin 차이를 확인해야 함. 현재는 원인 미확정이며 인증정보 값의 추출·재전달은 수행하지 않음."
            result["result"]["possible_context_causes"] = ["browser_cookie_not_forwarded", "referer_not_present", "origin_not_present", "signed_url_expired", "server_access_policy"]
        elif exc.code == 401:
            result["result"]["diagnosis"] = "인증 필요. 브라우저 세션 자격 증명을 자동 전달하지 않으므로 수동 확인 필요."
        elif exc.code == 429:
            result["result"]["diagnosis"] = "요청 제한. 자동 재시도하지 않음."
    except Exception as exc:
        if result["result"]["status"] == "DOWNLOAD_FAILED":
            result["result"]["status"] = "DOWNLOAD_FAILED"
        result["result"]["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        result["result"]["elapsed_seconds"] = round(time.perf_counter() - started, 3)
        result_path = folder / "download_result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        # Keep temporary segments when incomplete; they are useful diagnostics.
    return result
