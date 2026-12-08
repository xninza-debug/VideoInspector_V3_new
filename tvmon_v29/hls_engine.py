# -*- coding: utf-8 -*-
"""TVMON HLS VOD parser/downloader for ordinary, unencrypted HTTP resources.

No browser credentials are extracted or replayed. No keys are fetched, no
AES/SAMPLE-AES decryption is attempted, and no DRM/access-control bypass occurs.
"""
from __future__ import annotations
import hashlib
import json
import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError

MAX_PLAYLIST_BYTES = 4 * 1024 * 1024
MAX_SEGMENTS = 10000
MAX_RESOURCE_BYTES = 512 * 1024 * 1024
MAX_TOTAL_BYTES = 2 * 1024 * 1024 * 1024
TIMEOUT = 30
UA = "TVMON-Diagnostic/2.9.5"


def _same_origin(a: str, b: str) -> bool:
    pa, pb = urlparse(a), urlparse(b)
    return (pa.scheme.lower(), pa.hostname, pa.port or (443 if pa.scheme == "https" else 80)) == (pb.scheme.lower(), pb.hostname, pb.port or (443 if pb.scheme == "https" else 80))


def _request_headers(source_url: str, target_url: str, supplied: dict | None) -> dict:
    # Forward the browser's ordinary request context. Credentials are only
    # forwarded to the same origin as the observed playlist URL.
    allowed = {"user-agent", "accept", "accept-language", "referer", "origin", "cookie", "authorization"}
    result = {"User-Agent": UA, "Accept": "*/*"}
    if supplied:
        same = _same_origin(source_url, target_url)
        for key, value in supplied.items():
            low = str(key).lower()
            if low in allowed and (same or low not in ("cookie", "authorization")):
                result[str(key)] = str(value)
    return result


def _request(url: str, byte_range=None, headers=None):
    headers = dict(headers or {})
    headers.setdefault("User-Agent", UA)
    headers.setdefault("Accept", "*/*")
    if byte_range:
        start, length = byte_range
        headers["Range"] = f"bytes={start}-{start + length - 1}"
    req = Request(url, headers=headers, method="GET")
    return urlopen(req, timeout=TIMEOUT)


def _fetch_text(url: str, headers=None) -> tuple[str, int]:
    with _request(url, headers=headers) as response:
        status = response.getcode()
        if status != 200:
            raise RuntimeError(f"playlist expected HTTP 200, received {status}")
        raw = response.read(MAX_PLAYLIST_BYTES + 1)
        if len(raw) > MAX_PLAYLIST_BYTES:
            raise RuntimeError("playlist exceeds 4 MiB safety limit")
    return raw.decode("utf-8-sig", errors="replace"), len(raw)


def _attrs(raw: str) -> dict:
    result, token, quoted, parts = {}, "", False, []
    for ch in raw:
        if ch == '"':
            quoted = not quoted
        if ch == "," and not quoted:
            parts.append(token)
            token = ""
        else:
            token += ch
    if token:
        parts.append(token)
    for part in parts:
        if "=" in part:
            key, value = part.split("=", 1)
            result[key.strip()] = value.strip().strip('"')
    return result


def _parse_range(raw: str | None, previous_end: int | None = None):
    if not raw:
        return None
    match = re.fullmatch(r"(\d+)(?:@(\d+))?", raw.strip())
    if not match:
        raise RuntimeError(f"invalid HLS byte range: {raw}")
    length = int(match.group(1))
    start = int(match.group(2)) if match.group(2) is not None else previous_end
    if length <= 0 or start is None:
        raise RuntimeError(f"implicit HLS byte range has no previous offset: {raw}")
    return (start, length)


def parse_playlist(text: str, base_url: str) -> dict:
    lines = [line.strip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n") if line.strip()]
    if not lines or lines[0] != "#EXTM3U":
        raise ValueError("invalid HLS playlist: #EXTM3U is missing")

    variants, segments, encryption = [], [], []
    audio_groups = set()
    init_segment = None
    pending_variant = None
    pending_duration = None
    pending_range = None
    previous_range_end = None
    previous_range_url = None
    endlist = False
    playlist_type = None
    discontinuities = 0

    for line in lines[1:]:
        if line.startswith("#EXT-X-STREAM-INF:"):
            pending_variant = _attrs(line.split(":", 1)[1])
        elif line.startswith("#EXT-X-MEDIA:"):
            attrs = _attrs(line.split(":", 1)[1])
            if attrs.get("TYPE", "").upper() == "AUDIO" and attrs.get("URI"):
                audio_groups.add(attrs.get("GROUP-ID", ""))
        elif line.startswith("#EXT-X-KEY:") or line.startswith("#EXT-X-SESSION-KEY:"):
            attrs = _attrs(line.split(":", 1)[1])
            method = attrs.get("METHOD", "UNKNOWN").upper()
            if method != "NONE":
                encryption.append({
                    "method": method,
                    "keyformat": attrs.get("KEYFORMAT", "identity"),
                    "key_uri_present": bool(attrs.get("URI")),
                    "iv_present": bool(attrs.get("IV")),
                })
        elif line.startswith("#EXT-X-MAP:"):
            attrs = _attrs(line.split(":", 1)[1])
            if not attrs.get("URI"):
                raise RuntimeError("EXT-X-MAP has no URI")
            map_url = urljoin(base_url, attrs["URI"])
            map_range = _parse_range(attrs.get("BYTERANGE"))
            init_segment = {"url": map_url, "byte_range": map_range}
        elif line.startswith("#EXT-X-BYTERANGE:"):
            pending_range = line.split(":", 1)[1]
        elif line.startswith("#EXTINF:"):
            try:
                pending_duration = float(line.split(":", 1)[1].split(",", 1)[0])
            except ValueError:
                pending_duration = None
        elif line == "#EXT-X-ENDLIST":
            endlist = True
        elif line.startswith("#EXT-X-PLAYLIST-TYPE:"):
            playlist_type = line.split(":", 1)[1].upper()
        elif line == "#EXT-X-DISCONTINUITY":
            discontinuities += 1
        elif line.startswith("#"):
            continue
        else:
            absolute = urljoin(base_url, line)
            if pending_variant is not None:
                variants.append({
                    "url": absolute,
                    "bandwidth": int(pending_variant.get("BANDWIDTH", "0") or 0),
                    "average_bandwidth": int(pending_variant.get("AVERAGE-BANDWIDTH", "0") or 0),
                    "resolution": pending_variant.get("RESOLUTION"),
                    "codecs": pending_variant.get("CODECS"),
                    "audio_group": pending_variant.get("AUDIO"),
                })
                pending_variant = None
                continue
            byte_range = None
            if pending_range:
                prev_end = previous_range_end if previous_range_url == absolute else None
                byte_range = _parse_range(pending_range, prev_end)
                previous_range_end = byte_range[0] + byte_range[1]
                previous_range_url = absolute
            else:
                previous_range_end = None
                previous_range_url = None
            segments.append({"url": absolute, "duration": pending_duration, "byte_range": byte_range})
            pending_duration = None
            pending_range = None

    return {
        "variants": variants,
        "segments": segments,
        "init_segment": init_segment,
        "encrypted": encryption,
        "endlist": endlist,
        "playlist_type": playlist_type,
        "audio_groups": sorted(x for x in audio_groups if x),
        "discontinuities": discontinuities,
        "target_duration": next((x.split(":", 1)[1] for x in lines if x.startswith("#EXT-X-TARGETDURATION:")), None),
        "media_sequence": next((x.split(":", 1)[1] for x in lines if x.startswith("#EXT-X-MEDIA-SEQUENCE:")), None),
    }


def _fetch_resource(url: str, destination: Path, byte_range=None, headers=None) -> int:
    total = 0
    with _request(url, byte_range=byte_range, headers=headers) as response:
        status = response.getcode()
        if byte_range:
            if status != 206:
                raise RuntimeError(f"byte-range resource expected HTTP 206, received {status}")
            expected = byte_range[1]
            content_range = response.headers.get("Content-Range", "")
            match = re.match(r"bytes\s+(\d+)-(\d+)/(\d+|\*)", content_range, re.I)
            if not match or int(match.group(1)) != byte_range[0] or int(match.group(2)) != byte_range[0] + expected - 1:
                raise RuntimeError(f"Content-Range mismatch: expected={byte_range}, received={content_range or 'missing'}")
        else:
            if status != 200:
                raise RuntimeError(f"resource expected HTTP 200, received {status}")
            expected = None
        with destination.open("wb") as output:
            while True:
                block = response.read(1024 * 1024)
                if not block:
                    break
                total += len(block)
                if total > MAX_RESOURCE_BYTES:
                    raise RuntimeError("single resource exceeds 512 MiB safety limit")
                output.write(block)
    if total <= 0:
        raise RuntimeError("empty media resource")
    if expected is not None and total != expected:
        raise RuntimeError(f"byte-range length mismatch: expected={expected}, received={total}")
    return total


def process_manifest(manifest_url: str, body: bytes, output_dir: Path, request_headers: dict | None = None) -> dict:
    """Download only complete, unencrypted HLS VOD resources using ordinary HTTP.

    The captured playlist body is used for the first request. Ordinary browser
    request headers are reused for same-origin media resources; credentials are
    not forwarded to a different origin.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_dir = output_dir / "manifests"
    manifest_dir.mkdir(parents=True, exist_ok=True)
    if len(body) > MAX_PLAYLIST_BYTES:
        return {"ok": False, "status": "MANIFEST_TOO_LARGE", "url": manifest_url, "bytes": len(body)}

    stamp_ms = int(time.time() * 1000)
    original_file = manifest_dir / f"hls_{stamp_ms}.m3u8"
    original_file.write_bytes(body)
    chain = [manifest_url]
    try:
        parsed = parse_playlist(body.decode("utf-8-sig", "replace"), manifest_url)
        if parsed["encrypted"]:
            return {"ok": False, "status": "ENCRYPTED_STREAM_NOT_DOWNLOADED", "url": manifest_url,
                    "playlist_url": manifest_url, "encryption": parsed["encrypted"],
                    "segment_count": len(parsed["segments"]),
                    "reason": "Encryption/key signaling was detected. No key retrieval or decryption is performed."}
        if parsed["variants"]:
            usable = [variant for variant in parsed["variants"] if variant["url"]]
            if not usable:
                return {"ok": False, "status": "MASTER_WITHOUT_VARIANTS", "url": manifest_url}
            selected = max(usable, key=lambda v: (v["average_bandwidth"] or v["bandwidth"], v["resolution"] or ""))
            if selected.get("audio_group") in parsed["audio_groups"]:
                return {"ok": False, "status": "SEPARATE_AUDIO_RENDITION_REQUIRED", "url": manifest_url,
                        "selected_variant": selected, "audio_groups": parsed["audio_groups"],
                        "reason": "Separate audio rendition is declared; muxing is not implemented."}
            variant_url = selected["url"]
            variant_body_text, variant_bytes = _fetch_text(variant_url, headers=_request_headers(manifest_url, variant_url, request_headers))
            chain.append(variant_url)
            variant_file = manifest_dir / f"hls_variant_{stamp_ms}.m3u8"
            variant_file.write_text(variant_body_text, encoding="utf-8")
            parsed = parse_playlist(variant_body_text, variant_url)
            if parsed["variants"]:
                return {"ok": False, "status": "NESTED_MASTER_UNSUPPORTED", "url": manifest_url,
                        "playlist_chain": chain}
        if parsed["encrypted"]:
            return {"ok": False, "status": "ENCRYPTED_STREAM_NOT_DOWNLOADED", "url": manifest_url,
                    "playlist_url": chain[-1], "encryption": parsed["encrypted"],
                    "segment_count": len(parsed["segments"]),
                    "reason": "Encryption/key signaling was detected. No key retrieval, license exchange, or decryption is performed."}
        if not parsed["endlist"]:
            return {"ok": False, "status": "LIVE_OR_INCOMPLETE_PLAYLIST", "url": manifest_url,
                    "playlist_url": chain[-1], "segment_count": len(parsed["segments"]),
                    "reason": "EXT-X-ENDLIST is absent; a complete VOD snapshot is not established."}
        if not parsed["segments"]:
            return {"ok": False, "status": "NO_MEDIA_SEGMENTS", "url": manifest_url}
        if len(parsed["segments"]) > MAX_SEGMENTS:
            return {"ok": False, "status": "SEGMENT_LIMIT_EXCEEDED", "segment_count": len(parsed["segments"])}

        run_stamp = time.strftime("%Y%m%d_%H%M%S") + f"_{stamp_ms % 1000:03d}"
        stream_dir = output_dir / "downloads" / f"hls_{run_stamp}"
        stream_dir.mkdir(parents=True, exist_ok=True)
        extension = ".mp4" if parsed["init_segment"] else ".ts"
        combined = stream_dir / f"stream{extension}"
        temporary = combined.with_suffix(combined.suffix + ".part")
        digest = hashlib.sha256()
        total_bytes = 0
        segment_log = []
        try:
            with temporary.open("wb") as output:
                if parsed["init_segment"]:
                    init = parsed["init_segment"]
                    init_path = stream_dir / "init_segment.tmp"
                    init_bytes = _fetch_resource(init["url"], init_path, init["byte_range"], headers=_request_headers(manifest_url, init["url"], request_headers))
                    data = init_path.read_bytes()
                    output.write(data)
                    digest.update(data)
                    total_bytes += init_bytes
                    init_path.unlink(missing_ok=True)
                for index, segment in enumerate(parsed["segments"], 1):
                    part_path = stream_dir / f"segment_{index:05d}.tmp"
                    size = _fetch_resource(segment["url"], part_path, segment["byte_range"], headers=_request_headers(manifest_url, segment["url"], request_headers))
                    data = part_path.read_bytes()
                    output.write(data)
                    digest.update(data)
                    total_bytes += size
                    part_path.unlink(missing_ok=True)
                    if total_bytes > MAX_TOTAL_BYTES:
                        raise RuntimeError("combined stream exceeds 2 GiB safety limit")
                    segment_log.append({"index": index, "url": segment["url"],
                                        "http_status": 206 if segment["byte_range"] else 200,
                                        "bytes": size, "duration": segment["duration"],
                                        "byte_range": segment["byte_range"]})
            if total_bytes <= 0:
                raise RuntimeError("combined HLS output is empty")
            temporary.replace(combined)
        except Exception as exc:
            temporary.unlink(missing_ok=True)
            http_status = exc.code if isinstance(exc, HTTPError) else None
            report = {"status": "FAILED", "error": repr(exc), "http_status": http_status, "playlist_chain": chain,
                      "completed_segments": len(segment_log), "segments_total": len(parsed["segments"]),
                      "segments": segment_log}
            report_path = stream_dir / "segment_report.json"
            report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
            return {"ok": False, "status": "SEGMENT_HTTP_ERROR" if http_status else "SEGMENT_DOWNLOAD_FAILED", "http_status": http_status,
                    "url": manifest_url, "playlist_url": chain[-1], "completed_segments": len(segment_log),
                    "segment_count": len(parsed["segments"]), "error": repr(exc),
                    "report": str(report_path.relative_to(output_dir))}

        report = {
            "schema": "TVMON HLS report V2.9.6",
            "status": "DOWNLOADED",
            "manifest_url": manifest_url,
            "playlist_chain": chain,
            "playlist_type": parsed["playlist_type"],
            "target_duration": parsed["target_duration"],
            "media_sequence": parsed["media_sequence"],
            "discontinuities": parsed["discontinuities"],
            "segment_count": len(segment_log),
            "total_bytes": total_bytes,
            "sha256": digest.hexdigest(),
            "file": str(combined.relative_to(output_dir)),
            "container_guess": extension,
            "segments": segment_log,
        }
        report_path = stream_dir / "segment_report.json"
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        return {"ok": True, "status": "HLS_DOWNLOADED", "url": manifest_url,
                "playlist_url": chain[-1], "segment_count": len(segment_log),
                "bytes": total_bytes, "sha256": digest.hexdigest(),
                "file": str(combined.relative_to(output_dir)),
                "report": str(report_path.relative_to(output_dir))}
    except Exception as exc:
        http_status = exc.code if isinstance(exc, HTTPError) else None
        return {"ok": False, "status": "PLAYLIST_HTTP_ERROR" if http_status else "HLS_ANALYSIS_FAILED",
                "http_status": http_status, "url": manifest_url, "error": repr(exc)}
