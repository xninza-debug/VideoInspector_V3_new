"""Strict, evidence-based HLS VOD downloader for VideoInspector V3 V24.

Only downloads ordinary HTTP(S) playlist/segment resources. It does not extract
browser credentials, bypass access controls, decrypt streams, or defeat DRM.
"""
from __future__ import annotations
import json, re, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin, urlparse

MAX_PLAYLIST_BYTES = 4 * 1024 * 1024
MAX_SEGMENTS = 10000
MAX_TOTAL_BYTES = 4 * 1024 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024
MAX_PARALLEL_SEGMENTS = 8

def _headers(url):
    return {
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/159.0.0.0 Safari/537.36"),
        "Accept": "*/*",
        "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    }

def _request(url, byte_range=None, timeout=45):
    headers = _headers(url)
    if byte_range:
        start, length = byte_range
        headers["Range"] = f"bytes={start}-{start + length - 1}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    return urllib.request.urlopen(req, timeout=timeout)

def fetch_text(url, timeout=45):
    with _request(url, timeout=timeout) as response:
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
            "audio_groups": sorted(x for x in audio_groups if x)}

def _fetch_resource(url, destination, byte_range=None):
    total = 0
    with _request(url, byte_range=byte_range, timeout=90) as response:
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

def download_hls(manifest_url, candidate_id, output_root, session_name, output_dir=None, output_basename=None, source_metadata=None):
    started = time.perf_counter()
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id or "HLS_CANDIDATE")[:100]
    folder = Path(output_dir) if output_dir else (Path(output_root) / session_name / safe_id)
    folder.mkdir(parents=True, exist_ok=True)
    output_basename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", output_basename or "assembled_video").strip(" ._")[:100] or "assembled_video"
    result = {
        "schema": "VideoInspector V3 HLS download v30",
        "manifest_url": manifest_url,
        "source": source_metadata or {},
        "policy": {"browser_cookies_sent": False, "authorization_sent": False,
                   "credential_extraction": False, "drm_bypass": False, "retries": 0},
        "result": {"status": "DOWNLOAD_FAILED", "segments_total": 0,
                   "segments_downloaded": 0, "bytes": 0, "output_path": None,
                   "error": None, "validation": None, "segment_log": []}
    }
    tmp_dir = folder / "segments_tmp"
    tmp_dir.mkdir(exist_ok=True)
    try:
        playlist_url = manifest_url
        playlist = parse_media_playlist(fetch_text(playlist_url), playlist_url)
        if playlist["variants"]:
            valid = [v for v in playlist["variants"] if v["uri"]]
            if not valid:
                raise RuntimeError("Master playlist has no usable variant URI")
            chosen = max(valid, key=lambda v: v["bandwidth"])
            attrs = chosen["attrs"]
            if attrs.get("AUDIO") in playlist["audio_groups"]:
                result["result"]["status"] = "SEPARATE_AUDIO_RENDITION_REQUIRED"
                raise RuntimeError("Selected video variant references a separate audio rendition; audio muxing is not implemented.")
            playlist_url = chosen["uri"]
            playlist = parse_media_playlist(fetch_text(playlist_url), playlist_url)
        if playlist["variants"]:
            raise RuntimeError("Nested HLS master playlists are not supported")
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
            n = _fetch_resource(init["url"], path, init["byte_range"])
            total_bytes += n
            parts.append(path)
            result["result"]["init_bytes"] = n
        # Segment URLs are already explicitly listed in the observed playlist.
        # Fetch these ordinary unencrypted VOD resources concurrently, without
        # browser credentials, retries, or access-control workarounds.
        segment_paths = [tmp_dir / f"segment_{idx:05d}.bin"
                         for idx in range(1, len(segments) + 1)]
        segment_results = {}
        with ThreadPoolExecutor(max_workers=min(MAX_PARALLEL_SEGMENTS, len(segments))) as pool:
            futures = {
                pool.submit(_fetch_resource, seg["url"], segment_paths[idx], seg["byte_range"]): idx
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
        result["result"]["status"] = "DOWNLOAD_SUCCESS" if valid else "DOWNLOADED_VALIDATION_UNCONFIRMED"
        result["result"]["whole_file_playback_tested"] = False
        if not valid:
            result["result"]["error"] = "Container signature validation did not pass; output retained for inspection."
        else:
            import shutil
            shutil.rmtree(tmp_dir, ignore_errors=True)
    except urllib.error.HTTPError as exc:
        result["result"]["status"] = "DOWNLOAD_BLOCKED" if exc.code in (401,403,429) else "DOWNLOAD_HTTP_ERROR"
        result["result"]["error"] = f"HTTP {exc.code}: {exc.reason}"
        if exc.code == 403:
            result["result"]["diagnosis"] = "접근 거부. URL 만료, Referer 정책, 세션 인증 또는 서버 접근 정책 가능성. 인증정보 자동 추출/우회는 수행하지 않음."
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
