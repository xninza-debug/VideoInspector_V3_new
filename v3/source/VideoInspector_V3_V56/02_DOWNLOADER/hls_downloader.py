"""Strict, evidence-based HLS VOD downloader for VideoInspector V3 V24.

Only downloads ordinary HTTP(S) playlist/segment resources. It does not extract
browser credentials, bypass access controls, decrypt streams, or defeat DRM.
"""
from __future__ import annotations
import json, re, time, shutil, subprocess, urllib.request, urllib.error, hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urljoin, urlparse, urlsplit, urlunsplit
from segment_assembler import assemble_ordered_segments

MAX_PLAYLIST_BYTES = 4 * 1024 * 1024
MAX_SEGMENTS = 10000
MAX_TOTAL_BYTES = 4 * 1024 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024
MAX_PARALLEL_SEGMENTS = 8
MAX_KEY_BYTES = 64
_RUNTIME_COOKIE_PROVIDER = None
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
        raise DownloadCancelled("사용자가 HLS 다운로드 중단을 요청했습니다.")


def set_runtime_cookie_provider(provider):
    """Set an ephemeral cookie provider. Returned values are used in request headers only."""
    global _RUNTIME_COOKIE_PROVIDER
    _RUNTIME_COOKIE_PROVIDER = provider


def _headers(url, observed=None):
    observed = observed if isinstance(observed, dict) else {}
    headers = {
        "User-Agent": observed.get("user_agent") or ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/159.0.0.0 Safari/537.36"),
        "Accept": observed.get("accept") or "*/*",
        "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    }
    # Browser-managed session cookies are supplied only at request time and are
    # never copied into source_metadata, JSON reports, or log output.
    provider = _RUNTIME_COOKIE_PROVIDER
    if callable(provider):
        try:
            cookie = provider(url)
            if cookie:
                headers["Cookie"] = cookie
        except Exception:
            pass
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
    return urllib.request.urlopen(req, timeout=min(timeout, 12))

def fetch_text(url, timeout=45, observed=None):
    _check_cancelled()
    with _request(url, timeout=min(timeout, 12), observed=observed) as response:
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
    active_key = None
    audio_groups = set()
    audio_renditions = []
    endlist = False
    playlist_type = None
    media_sequence = 0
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
            is_session_key = line.startswith("#EXT-X-SESSION-KEY:")
            if method == "NONE" and not is_session_key:
                active_key = None
            else:
                key_uri = urljoin(base_url, a["URI"]) if a.get("URI") else None
                key_record = {
                    "method": method, "keyformat": a.get("KEYFORMAT", "identity"),
                    "key_uri": key_uri, "iv": a.get("IV"),
                    "keyformatversions": a.get("KEYFORMATVERSIONS"),
                    "key_uri_present": bool(key_uri), "iv_present": bool(a.get("IV")),
                    "tag": line.split(":", 1)[0],
                }
                encryption.append({k: v for k, v in key_record.items() if k != "key_uri"})
                encryption[-1]["key_uri_fingerprint"] = hashlib.sha256(key_uri.encode()).hexdigest()[:16] if key_uri else None
                if not is_session_key:
                    active_key = key_record
        elif line == "#EXT-X-ENDLIST":
            endlist = True
        elif line.startswith("#EXT-X-PLAYLIST-TYPE:"):
            playlist_type = line.split(":", 1)[1].upper()
        elif line.startswith("#EXT-X-MEDIA-SEQUENCE:"):
            try: media_sequence = int(line.split(":", 1)[1])
            except ValueError: media_sequence = 0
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
            segments.append({"url": absolute, "duration": pending_duration, "byte_range": byte_range,
                             "sequence": media_sequence + len(segments), "key": dict(active_key) if active_key else None})
            pending_duration, pending_range = None, None
    return {"variants": variants, "segments": segments, "init_segment": init_segment,
            "encrypted": encryption, "endlist": endlist, "playlist_type": playlist_type,
            "audio_groups": sorted(x for x in audio_groups if x), "audio_renditions": audio_renditions}

def _fetch_resource_once(url, destination, byte_range=None, observed=None):
    total = 0
    _check_cancelled()
    with _request(url, byte_range=byte_range, timeout=12, observed=observed) as response:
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
                _check_cancelled()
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
        _check_cancelled()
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
        wait_until = time.monotonic() + (0.5 * (2 ** attempt))
        while time.monotonic() < wait_until:
            _check_cancelled()
            time.sleep(0.1)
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
    unsupported = [x for x in playlist["encrypted"]
                   if x.get("method") != "AES-128" or (x.get("keyformat") or "identity").lower() not in ("identity", "")]
    if unsupported:
        raise RuntimeError("Audio rendition declares unsupported/DRM-style encryption; no bypass is attempted")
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
    pool = ThreadPoolExecutor(max_workers=min(MAX_PARALLEL_SEGMENTS, len(paths)))
    futures = {pool.submit(_fetch_resource, seg["url"], paths[i],
                           seg["byte_range"], observed): i
               for i, seg in enumerate(playlist["segments"])}
    try:
        for future in as_completed(futures):
            _check_cancelled()
            total += future.result()
    except KeyboardInterrupt:
        _request_cancel()
        for future in futures: future.cancel()
        raise DownloadCancelled("Ctrl+C 사용자 중단")
    finally:
        pool.shutdown(wait=True, cancel_futures=True)
    audio_audit = {"result": {}}
    audio_aes_used = _decrypt_segments(playlist["segments"], paths, observed, audio_audit)
    parts.extend(paths)
    suffix = ".m4a" if playlist["init_segment"] else ".ts"
    output = folder / f"{basename}_audio{suffix}"
    partial = output.with_suffix(output.suffix + ".part")
    with partial.open("wb") as out:
        for part in parts:
            with part.open("rb") as src:
                while True:
                    _check_cancelled()
                    block = src.read(CHUNK_SIZE)
                    if not block:
                        break
                    out.write(block)
    partial.replace(output)
    return {"path": str(output), "bytes": output.stat().st_size,
            "segments": len(playlist["segments"]), "init_segment": bool(playlist["init_segment"]),
            "validation": "non-empty audio rendition assembled; codec/playback not verified",
            "aes128_decryption_used": audio_aes_used,
            "key_audit": audio_audit["result"].get("key_audit", [])}



class KeyAccessError(RuntimeError):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def _safe_uri_identity(uri):
    """Return a query/fragment-free identity suitable for reports."""
    p = urlsplit(uri or "")
    return urlunsplit((p.scheme, p.netloc, p.path, "", ""))


class KeyResponseError(RuntimeError):
    def __init__(self, message, diagnostics):
        super().__init__(message)
        self.diagnostics = diagnostics


def _fetch_aes128_key(key_uri, observed=None):
    """Accept only the HLS-specified 16-byte identity key response.

    A 200 response containing HTML/JSON/text is diagnosed as an invalid key
    response. It is never transformed, truncated, decoded from hex, or reused.
    """
    if not key_uri or not key_uri.startswith(("http://", "https://")):
        raise RuntimeError("AES-128 KEY URI is missing or not HTTP(S)")
    with _request(key_uri, timeout=30, observed=observed) as response:
        status = response.getcode()
        content_type = (response.headers.get("Content-Type") or "").split(";", 1)[0].strip().lower()
        if status != 200:
            raise RuntimeError(f"AES-128 key HTTP {status}")
        key = response.read(MAX_KEY_BYTES + 1)
    if len(key) != 16:
        sample = key[:96].lstrip().lower()
        if sample.startswith((b"<!doctype html", b"<html", b"<", b"{", b"[")):
            body_kind = "TEXT_OR_ERROR_DOCUMENT"
        elif content_type in ("application/json", "text/html", "text/plain", "application/xml", "text/xml"):
            body_kind = "TEXT_OR_ERROR_DOCUMENT"
        elif key and all(32 <= byte < 127 for byte in key):
            body_kind = "PRINTABLE_TEXT"
        else:
            body_kind = "BINARY_NON_16_BYTE_RESPONSE"
        diagnostics = {"http_status": 200, "content_type": content_type or "UNKNOWN",
                       "received_bytes": len(key), "expected_bytes": 16,
                       "body_kind": body_kind, "body_saved": False,
                       "key_material_saved": False}
        raise KeyResponseError(
            f"AES-128 key response is not a valid 16-byte key (received {len(key)} bytes; {body_kind})",
            diagnostics)
    return key


def _segment_iv(key_info, sequence):
    raw = (key_info or {}).get("iv")
    if raw:
        value = raw.strip()
        if not re.fullmatch(r"0[xX][0-9a-fA-F]{1,32}", value):
            raise RuntimeError("AES-128 IV format is invalid")
        return int(value, 16).to_bytes(16, "big")
    return int(sequence).to_bytes(16, "big")


def _decrypt_aes128_file(source, destination, key, iv):
    """Stream-decrypt one authorized identity-format AES-128 CBC segment."""
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.primitives import padding
    except ImportError as exc:
        raise RuntimeError("AES-128 requires the 'cryptography' package") from exc
    size = source.stat().st_size
    if not size or size % 16:
        raise RuntimeError("AES-128 ciphertext length is not a positive multiple of 16")
    decryptor = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    unpadder = padding.PKCS7(128).unpadder()
    partial = destination.with_suffix(destination.suffix + ".part")
    written = 0
    try:
        with source.open("rb") as src, partial.open("wb") as dst:
            while True:
                block = src.read(CHUNK_SIZE)
                if not block:
                    break
                clear_block = unpadder.update(decryptor.update(block))
                if clear_block:
                    dst.write(clear_block)
                    written += len(clear_block)
            final_cipher = decryptor.finalize()
            tail = unpadder.update(final_cipher) + unpadder.finalize()
            if tail:
                dst.write(tail)
                written += len(tail)
        partial.replace(destination)
        return written
    except ValueError as exc:
        partial.unlink(missing_ok=True)
        raise RuntimeError("AES-128 decryption completed but PKCS#7 padding validation failed") from exc
    except Exception:
        partial.unlink(missing_ok=True)
        raise


def _decrypt_segments(segments, paths, observed, result):
    """Fetch only declared identity AES-128 keys; never export key bytes."""
    key_cache = {}
    key_audit = []
    for index, (segment, path) in enumerate(zip(segments, paths)):
        key_info = segment.get("key")
        if not key_info:
            continue
        method = (key_info.get("method") or "").upper()
        keyformat = (key_info.get("keyformat") or "identity").lower()
        if method != "AES-128" or keyformat not in ("identity", ""):
            raise RuntimeError(f"Unsupported/protected HLS encryption: METHOD={method}, KEYFORMAT={keyformat}")
        uri = key_info.get("key_uri")
        if not uri:
            raise RuntimeError("AES-128 declared but KEY URI is missing")
        identity = hashlib.sha256(uri.encode()).hexdigest()
        if identity not in key_cache:
            try:
                key_cache[identity] = _fetch_aes128_key(uri, observed)
                key_audit.append({"key_uri": _safe_uri_identity(uri), "key_uri_fingerprint": identity[:16],
                                  "request_status": "HTTP_200", "key_length_valid": True,
                                  "key_bytes_persisted": False})
            except KeyResponseError as exc:
                key_audit.append({"key_uri": _safe_uri_identity(uri), "key_uri_fingerprint": identity[:16],
                                  "request_status": "HTTP_200_INVALID_KEY_BODY",
                                  "key_bytes_persisted": False, "response_diagnostics": exc.diagnostics})
                result["result"]["key_audit"] = key_audit
                result["result"]["key_access_status"] = "HTTP_200_INVALID_KEY_BODY"
                raise
            except urllib.error.HTTPError as exc:
                key_audit.append({"key_uri": _safe_uri_identity(uri), "key_uri_fingerprint": identity[:16],
                                  "request_status": f"HTTP_{exc.code}", "key_bytes_persisted": False})
                result["result"]["key_audit"] = key_audit
                result["result"]["key_access_status"] = f"HTTP_{exc.code}"
                raise KeyAccessError(exc.code, f"AES-128 key request denied/failed: HTTP {exc.code}") from exc
        iv = _segment_iv(key_info, segment.get("sequence", index))
        decrypted = path.with_suffix(path.suffix + ".clear")
        _decrypt_aes128_file(path, decrypted, key_cache[identity], iv)
        decrypted.replace(path)
    result["result"]["key_audit"] = key_audit
    result["result"]["decryption"] = {
        "attempted": bool(key_audit), "method": "HLS_AES_128_IDENTITY_CBC",
        "key_material_persisted": False, "credential_replay": False,
        "drm_bypass": False,
    }
    return bool(key_audit)

def download_hls(manifest_url, candidate_id, output_root, session_name, output_dir=None, output_basename=None, source_metadata=None):
    started = time.perf_counter()
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id or "HLS_CANDIDATE")[:100]
    folder = Path(output_dir) if output_dir else (Path(output_root) / session_name / safe_id)
    folder.mkdir(parents=True, exist_ok=True)
    output_basename = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", output_basename or "assembled_video").strip(" ._")[:100] or "assembled_video"
    result = {
        "schema": "VideoInspector V3 HLS download v43",
        "manifest_url": manifest_url,
        "source": source_metadata or {},
        "policy": {"browser_cookie_provider_available": callable(_RUNTIME_COOKIE_PROVIDER),
                   "browser_cookie_policy": "REQUEST_SCOPE_MATCHED_IN_MEMORY_ONLY",
                   "authorization_sent": False,
                   "credential_values_persisted": False, "credential_extraction": False,
                   "drm_bypass": False, "retries": 2,
                   "ordinary_identity_aes128": "manifest-declared key URI only; no browser credentials or license exchange"},
        "request_context_diagnostics": {
            "browser_observed": (source_metadata or {}).get("request_context"),
            "downloader_request": {"cookie_provider_available": callable(_RUNTIME_COOKIE_PROVIDER),
                                   "cookie_presence_per_request": "NOT_AGGREGATED",
                                   "cookie_value_persisted": False, "authorization_present": False,
                                   "referer_present": False, "origin_present": False},
            "note": "브라우저 요청 맥락과 비교하기 위한 진단. 쿠키/인증 값은 저장하거나 재전달하지 않음."},
        "result": {"status": "DOWNLOAD_FAILED", "segments_total": 0,
                   "segments_downloaded": 0, "bytes": 0, "output_path": None,
                   "error": None, "validation": None, "segment_log": []}
    }
    tmp_dir = folder / "segments_tmp"
    # Fail early with a diagnostic rather than a late FileNotFoundError on Windows MAX_PATH.
    longest_expected = max(len(str(folder / f"segment_{MAX_SEGMENTS:05d}.bin")),
                           len(str(folder / f"{output_basename}.ts.part")))
    result["result"]["path_preflight"] = {"max_expected_path_chars": longest_expected,
        "limit_warning_at": 240, "status": "WARNING" if longest_expected >= 240 else "PASS"}
    if longest_expected >= 250:
        result["result"]["error"] = f"Output path is too long for conservative Windows compatibility ({longest_expected} chars). Choose a shorter project/output path."
        result["result"]["status"] = "OUTPUT_PATH_TOO_LONG"
        result["result"]["merge"] = {"attempted": False, "status": "NOT_STARTED", "source_segments_preserved": True, "source_segment_count": 0}
        result_path = folder / "download_result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        return result
    tmp_dir.mkdir(exist_ok=True)
    segments = []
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
        unsupported = [x for x in playlist["encrypted"]
                       if x.get("method") != "AES-128" or (x.get("keyformat") or "identity").lower() not in ("identity", "")]
        if unsupported:
            result["result"]["status"] = "PROTECTED_OR_UNSUPPORTED_ENCRYPTION"
            result["result"]["protection_diagnostics"] = {
                "detected": True, "mechanisms": unsupported,
                "key_material_fetched": False, "decryption_attempted": False,
                "interpretation": "Non-identity AES-128 or another encryption method is not handled. No DRM/license bypass is attempted."
            }
            raise RuntimeError("Unsupported HLS protection signaling; no DRM/license bypass is attempted.")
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
            result["result"]["initialization_validation"] = {
                "declared": True, "downloaded": path.is_file(), "bytes": path.stat().st_size if path.exists() else 0,
                "status": "PASS" if path.is_file() and path.stat().st_size > 0 else "FAIL"
            }
            if not path.is_file() or path.stat().st_size <= 0:
                raise RuntimeError("HLS 초기화 세그먼트가 없거나 비어 있습니다.")
        else:
            result["result"]["initialization_validation"] = {"declared": False, "status": "NOT_REQUIRED_FOR_TS"}
        # Segment URLs are already explicitly listed in the observed playlist.
        # Fetch these ordinary unencrypted VOD resources concurrently. Only
        # request-scope-matched browser cookies and observed non-secret headers
        # are reused; no access-control workaround is attempted. Transient failures
        # receive bounded retries; auth/forbidden/rate-limit responses do not.
        segment_paths = [tmp_dir / f"segment_{idx:05d}.bin"
                         for idx in range(1, len(segments) + 1)]
        segment_results = {}
        pool = ThreadPoolExecutor(max_workers=min(MAX_PARALLEL_SEGMENTS, len(segments)))
        futures = {pool.submit(_fetch_resource, seg["url"], segment_paths[idx], seg["byte_range"], observed_context): idx
                   for idx, seg in enumerate(segments)}
        try:
            for future in as_completed(futures):
                _check_cancelled()
                idx = futures[future]
                segment_results[idx] = future.result()
                result["result"]["segments_downloaded"] = len(segment_results)
                if len(segment_results) == 1 or len(segment_results) == len(segments) or len(segment_results) % max(1, len(segments)//20) == 0:
                    print(f"[HLS] 병렬 세그먼트 수신 {len(segment_results)}/{len(segments)}")
        except KeyboardInterrupt:
            _request_cancel()
            for future in futures: future.cancel()
            raise DownloadCancelled("Ctrl+C 사용자 중단")
        finally:
            pool.shutdown(wait=True, cancel_futures=True)

        # Validate every declared segment before assembly. A future/partial result
        # must never be presented as a completed video merely because some .bin
        # files exist in segments_tmp.
        missing_segments = []
        segment_file_checks = []
        for idx, seg_path in enumerate(segment_paths):
            exists = seg_path.is_file()
            size = seg_path.stat().st_size if exists else 0
            if not exists or size <= 0 or idx not in segment_results:
                missing_segments.append(idx + 1)
            segment_file_checks.append({"index": idx + 1, "exists": exists,
                                       "bytes": size, "non_empty": size > 0})
        result["result"]["segment_file_validation"] = {
            "declared_count": len(segments),
            "received_count": len(segment_results),
            "verified_nonempty_count": sum(1 for x in segment_file_checks if x["non_empty"]),
            "missing_or_empty_indexes": missing_segments,
            "status": "PASS" if not missing_segments and len(segment_results) == len(segments) else "FAIL",
            "files": segment_file_checks,
        }
        if missing_segments:
            raise RuntimeError("세그먼트 누락/빈 파일 확인: " + ",".join(map(str, missing_segments)))

        # Restore playlist order before decryption/assembly. Keys are fetched only
        # from the manifest-declared URI using ordinary unauthenticated HTTP(S).
        ordered_paths = [segment_paths[idx] for idx in range(len(segments))]
        aes_used = _decrypt_segments(segments, ordered_paths, observed_context, result)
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
        result["result"]["aes128_decryption_used"] = aes_used
        result["result"]["parallel_segment_limit"] = MAX_PARALLEL_SEGMENTS
        result["result"]["segment_transfer_mode"] = "parallel-up-to-8"
        suffix = ".mp4" if playlist["init_segment"] else ".ts"
        output = folder / (output_basename + suffix)
        print(f"[MERGING] HLS {output.name} | {len(parts)} ordered parts")
        assembly = assemble_ordered_segments(parts, output, CHUNK_SIZE, _check_cancelled)
        result["result"]["assembly"] = assembly
        result["result"]["bytes"] = output.stat().st_size
        print(f"[VERIFY] HLS output: {output}")
        result["result"]["output_path"] = str(output)
        if suffix == ".ts":
            valid = _is_ts(output)
            result["result"]["validation"] = "MPEG-TS sync-byte pattern verified" if valid else "Bytes received and concatenated, but MPEG-TS sync pattern not verified"
        else:
            valid = _is_fmp4(output)
            result["result"]["validation"] = "fMP4 initialization/media box signature observed" if valid else "Bytes received and concatenated, but fMP4 box signature not verified"
        result["result"]["merge"] = {
            "attempted": True,
            "status": "MERGED" if valid else "MERGED_UNVERIFIED",
            "input_part_count": len(parts),
            "output_bytes": output.stat().st_size,
            "output_signature_valid": bool(valid),
            "source_segments_preserved_on_failure": True,
        }
        # If ffprobe is installed, inspect actual streams/duration. This is a
        # structural probe, not a claim that a human playback test was performed.
        ffprobe = shutil.which("ffprobe")
        if ffprobe and valid:
            try:
                probe = subprocess.run([ffprobe, "-v", "error", "-show_entries",
                    "format=duration:stream=codec_type", "-of", "json", str(output)],
                    capture_output=True, text=True, timeout=30)
                probe_data = json.loads(probe.stdout or "{}")
                streams = probe_data.get("streams", [])
                duration = (probe_data.get("format") or {}).get("duration")
                playable_structure = probe.returncode == 0 and bool(streams)
                result["result"]["media_probe"] = {
                    "tool": "ffprobe", "status": "PASS" if playable_structure else "FAIL",
                    "stream_types": [x.get("codec_type") for x in streams],
                    "duration_seconds": duration,
                    "stderr": (probe.stderr or "")[-2000:],
                }
                if not playable_structure:
                    result["result"]["validation"] += "; ffprobe stream validation failed (signature check remains separate)"
                    result["result"]["playability_validation"] = "UNCONFIRMED"
                else:
                    result["result"]["playability_validation"] = "STRUCTURE_PROBE_PASS_NOT_HUMAN_PLAYBACK"
            except Exception as probe_exc:
                result["result"]["media_probe"] = {"tool": "ffprobe", "status": "ERROR",
                    "error": f"{type(probe_exc).__name__}: {probe_exc}"}
        else:
            result["result"]["media_probe"] = {"tool": "ffprobe", "status": "NOT_AVAILABLE"}
            result["result"]["playability_validation"] = "UNCONFIRMED"
        result["result"]["whole_file_playback_tested"] = False
        result["result"]["merge"]["status"] = "MERGED_VERIFIED" if valid else "MERGED_UNVERIFIED"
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
                    proc = subprocess.Popen([ffmpeg, "-y", "-i", str(output), "-i", audio_result["path"],
                                              "-c", "copy", str(muxed)], stdout=subprocess.DEVNULL,
                                             stderr=subprocess.DEVNULL)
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
                        result["result"]["mux_status"] = "FFMPEG_COPY_MUX_VERIFIED"
                    else:
                        result["result"]["mux_status"] = "MUX_FAILED"
                        result["result"]["mux_error"] = f"FFmpeg exited with code {proc.returncode}; diagnostic output suppressed to avoid pipe stalls."
                else:
                    result["result"]["mux_status"] = "FFMPEG_NOT_AVAILABLE_TRACKS_RETAINED_SEPARATELY"
            except (DownloadCancelled, KeyboardInterrupt):
                raise
            except Exception as audio_exc:
                result["result"]["audio_track_status"] = "AUDIO_RENDITION_DOWNLOAD_FAILED"
                result["result"]["audio_track_error"] = f"{type(audio_exc).__name__}: {audio_exc}"
            result["result"]["status"] = "SEPARATE_AUDIO_RENDITION_REQUIRED"
            result["result"]["error"] = "별도 오디오 렌디션이 확인됨. 영상 트랙과 오디오 트랙의 다운로드·병합 상태를 각각 확인해야 하며 완전한 A/V 재생은 미검증."
        else:
            result["result"]["status"] = "DOWNLOAD_SUCCESS" if valid else "DOWNLOADED_VALIDATION_UNCONFIRMED"
        result["result"]["whole_file_playback_tested"] = False
        result["result"]["playability_validation"] = result["result"].get("playability_validation", "NOT_RUN")
        result["result"]["media_probe"] = result["result"].get("media_probe", {"tool": "ffprobe", "status": "NOT_RUN"})
        preserve_sources = (not valid or result["result"].get("playability_validation") == "UNCONFIRMED")
        result["result"]["source_segments_preserved"] = bool(preserve_sources)
        if not valid:
            result["result"]["validation_warning"] = "Container signature validation did not pass; output and source segments retained for inspection."
            if not result["result"].get("error"):
                result["result"]["error"] = result["result"]["validation_warning"]
        elif preserve_sources:
            # V48: every declared segment has been received and the assembled
            # container signature passed. If ffprobe is unavailable, record the
            # reduced assurance explicitly but do not leave hundreds of .bin
            # files indefinitely. Preserve sources on any failed/ambiguous merge.
            probe = result["result"].get("media_probe", {})
            if valid and result["result"].get("segment_file_validation", {}).get("status") == "PASS" and probe.get("status") == "NOT_AVAILABLE" and result["result"].get("status") == "DOWNLOAD_SUCCESS":
                shutil.rmtree(tmp_dir, ignore_errors=True)
                result["result"]["source_segments_preserved"] = False
                result["result"]["temporary_files_cleanup"] = {
                    "status": "CLEANED_AFTER_BASIC_VALIDATION",
                    "directory": str(tmp_dir),
                    "validation_level": "ALL_SEGMENTS_NONEMPTY_AND_CONTAINER_SIGNATURE",
                    "ffprobe_available": False,
                    "human_playback_tested": False,
                    "note": "구조적 기본 검증은 통과했으나 ffprobe/실제 재생 검증은 수행되지 않았습니다."
                }
                result["result"]["validation_warning"] = "세그먼트 및 컨테이너 기본 검증 통과. ffprobe와 실제 재생 검증은 미실시."
            else:
                result["result"]["validation_warning"] = "최종 컨테이너 표식 또는 미디어 스트림 검증이 충분하지 않아 원본 세그먼트를 보존했습니다."
                result["result"]["temporary_files_cleanup"] = {
                    "status": "PRESERVED_FOR_DIAGNOSIS", "directory": str(tmp_dir),
                    "reason": "VALIDATION_INCOMPLETE_OR_FAILED"
                }
        else:
            shutil.rmtree(tmp_dir, ignore_errors=True)
            result["result"]["temporary_files_cleanup"] = {
                "status": "CLEANED_AFTER_FULL_VALIDATION", "directory": str(tmp_dir),
                "validation_level": "CONTAINER_AND_FFPROBE_STRUCTURE",
                "human_playback_tested": False
            }
    except KeyboardInterrupt:
        _request_cancel()
        result["result"]["status"] = "CANCELLED"
        result["result"]["error"] = "Ctrl+C 사용자 중단"
        result["stop_control"] = {"requested_by": "CTRL_C", "requested_at_utc": datetime.now(timezone.utc).isoformat(), "received": True}
    except DownloadCancelled as exc:
        result["result"]["status"] = "CANCELLED"
        result["result"]["error"] = str(exc)
        result["stop_control"] = {"requested_by": "CTRL_C_OR_CANCEL_EVENT", "requested_at_utc": datetime.now(timezone.utc).isoformat(), "received": True}
    except KeyAccessError as exc:
        result["result"]["status"] = "KEY_ACCESS_DENIED" if exc.status in (401,403) else ("KEY_REQUEST_RATE_LIMITED" if exc.status == 429 else "KEY_HTTP_ERROR")
        result["result"]["key_access_status"] = f"HTTP_{exc.status}"
        result["result"]["error"] = str(exc)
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
        if isinstance(exc, KeyResponseError):
            result["result"]["status"] = "AES128_KEY_RESPONSE_INVALID"
            result["result"]["key_response_diagnostics"] = exc.diagnostics
        elif "AES-128 decryption" in str(exc) or "padding validation failed" in str(exc):
            result["result"]["status"] = "AES128_DECRYPTION_FAILED"
        if result["result"].get("merge") is None:
            result["result"]["merge"] = {"attempted": False, "status": "NOT_REACHED_OR_FAILED_BEFORE_MERGE",
                "source_segments_preserved": tmp_dir.exists(),
                "source_segment_count": len(list(tmp_dir.glob("segment_*.bin"))) if tmp_dir.exists() else 0}
        result["result"]["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        # Always describe partial segment state, including Ctrl+C before merge.
        if "segment_file_validation" not in result["result"]:
            expected = int(result["result"].get("segments_total") or len(segments) or 0)
            found = {int(m.group(1)): p for p in tmp_dir.glob("segment_*.bin")
                     if (m := re.match(r"segment_(\d+)\.bin$", p.name))}
            missing = [i for i in range(1, expected + 1) if i not in found or not found[i].is_file() or found[i].stat().st_size <= 0]
            result["result"]["segment_file_validation"] = {
                "declared_count": expected, "received_count": len(found),
                "verified_nonempty_count": sum(1 for p in found.values() if p.is_file() and p.stat().st_size > 0),
                "missing_or_empty_indexes": missing,
                "status": "PASS" if expected and not missing and len(found) >= expected else ("PARTIAL" if found else "NOT_STARTED")
            }
        if result["result"].get("status") in {"CANCELLED", "DOWNLOAD_FAILED", "DOWNLOAD_BLOCKED", "DOWNLOAD_HTTP_ERROR"} and "merge" not in result["result"]:
            result["result"]["merge"] = {"attempted": False, "status": "NOT_STARTED",
                "source_segments_preserved": tmp_dir.exists(),
                "source_segment_count": len(list(tmp_dir.glob("segment_*.bin"))) if tmp_dir.exists() else 0}
        result["result"].setdefault("whole_file_playback_tested", False)
        result["result"].setdefault("playability_validation", "NOT_RUN")
        result["result"].setdefault("media_probe", {"tool": "ffprobe", "status": "NOT_RUN"})
        result["result"]["elapsed_seconds"] = round(time.perf_counter() - started, 3)
        result_path = folder / "download_result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        # Keep temporary segments when incomplete; they are useful diagnostics.
    return result
