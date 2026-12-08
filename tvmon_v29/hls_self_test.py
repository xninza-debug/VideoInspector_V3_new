# -*- coding: utf-8 -*-
"""Offline HLS tests using a loopback-only synthetic HTTP server."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import hashlib
import threading
import tempfile
from hls_engine import process_manifest, _request_headers

SEG1 = b"TS-SEGMENT-ONE-LOCAL-TEST"
SEG2 = b"TS-SEGMENT-TWO-LOCAL-TEST"
INIT = b"FAKE-FMP4-INIT"
RANGE_DATA = b"0123456789ABCDEFGHIJ"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        routes = {
            "/high/media.m3u8": (200, "application/vnd.apple.mpegurl", b"#EXTM3U\n#EXT-X-PLAYLIST-TYPE:VOD\n#EXT-X-TARGETDURATION:4\n#EXTINF:4.0,\nseg1.ts?token=abc\n#EXTINF:4.0,\n../seg2.ts\n#EXT-X-ENDLIST\n"),
            "/high/seg1.ts": (200, "video/mp2t", SEG1),
            "/seg2.ts": (200, "video/mp2t", SEG2),
            "/encrypted.m3u8": (200, "application/vnd.apple.mpegurl", b"#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI=\"key.bin\"\n#EXTINF:4,\nseg1.ts\n#EXT-X-ENDLIST\n"),
            "/live.m3u8": (200, "application/vnd.apple.mpegurl", b"#EXTM3U\n#EXTINF:4,\nseg1.ts\n"),
            "/fmp4.m3u8": (200, "application/vnd.apple.mpegurl", b"#EXTM3U\n#EXT-X-MAP:URI=\"init.mp4\"\n#EXTINF:4,\nseg1.m4s\n#EXT-X-ENDLIST\n"),
            "/init.mp4": (200, "video/mp4", INIT),
            "/seg1.m4s": (200, "video/iso.segment", SEG1),
            "/audio-master.m3u8": (200, "application/vnd.apple.mpegurl", b"#EXTM3U\n#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID=\"aud\",NAME=\"English\",URI=\"audio.m3u8\"\n#EXT-X-STREAM-INF:BANDWIDTH=500000,AUDIO=\"aud\"\nvideo.m3u8\n"),
            "/range.m3u8": (200, "application/vnd.apple.mpegurl", b"#EXTM3U\n#EXT-X-BYTERANGE:10@0\n#EXTINF:4,\nrange.bin\n#EXT-X-BYTERANGE:10\n#EXTINF:4,\nrange.bin\n#EXT-X-ENDLIST\n"),
            "/range.bin": (200, "application/octet-stream", RANGE_DATA),
            "/forbidden.m3u8": (403, "text/plain", b"forbidden"),
            "/forbidden.ts": (403, "text/plain", b"forbidden"),
        }
        if path == "/range.bin":
            header = self.headers.get("Range", "")
            if header.startswith("bytes="):
                start_s, end_s = header[6:].split("-", 1)
                start, end = int(start_s), int(end_s)
                body = RANGE_DATA[start:end + 1]
                self.send_response(206)
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Range", f"bytes {start}-{end}/{len(RANGE_DATA)}")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers(); self.wfile.write(body); return
        item = routes.get(path)
        if not item:
            self.send_error(404); return
        status, ctype, body = item
        self.send_response(status); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def log_message(self, *args):
        pass

def run_hls_self_tests(output_dir: Path) -> dict:
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}/"
    results = {}
    try:
        with tempfile.TemporaryDirectory(prefix="tvmon_hls_test_") as tmp:
            root = Path(tmp)
            master = b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=100000\nlow/media.m3u8\n#EXT-X-STREAM-INF:BANDWIDTH=500000,RESOLUTION=1280x720\nhigh/media.m3u8\n"
            r = process_manifest(base + "master.m3u8", master, root)
            assert r["ok"] and r["segment_count"] == 2, r
            combined = (root / r["file"]).read_bytes()
            assert combined == SEG1 + SEG2, "segment order/concatenation mismatch"
            assert r["sha256"] == hashlib.sha256(combined).hexdigest()
            results["master_variant_relative_urls_query_and_concat"] = "PASS"
            results["combined_sha256"] = "PASS"

            e = process_manifest(base + "encrypted.m3u8", b"#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI=\"key.bin\"\n#EXTINF:4,\nseg1.ts\n#EXT-X-ENDLIST\n", root)
            assert e["status"] == "ENCRYPTED_STREAM_NOT_DOWNLOADED", e
            results["aes128_detected_without_key_or_decryption"] = "PASS"

            live = process_manifest(base + "live.m3u8", b"#EXTM3U\n#EXTINF:4,\nseg1.ts\n", root)
            assert live["status"] == "LIVE_OR_INCOMPLETE_PLAYLIST", live
            results["live_or_incomplete_playlist_guard"] = "PASS"

            f = process_manifest(base + "fmp4.m3u8", b"#EXTM3U\n#EXT-X-MAP:URI=\"init.mp4\"\n#EXTINF:4,\nseg1.m4s\n#EXT-X-ENDLIST\n", root)
            assert f["ok"] and (root / f["file"]).read_bytes() == INIT + SEG1, f
            results["fmp4_init_map"] = "PASS"

            a = process_manifest(base + "audio-master.m3u8", b"#EXTM3U\n#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID=\"aud\",NAME=\"English\",URI=\"audio.m3u8\"\n#EXT-X-STREAM-INF:BANDWIDTH=500000,AUDIO=\"aud\"\nvideo.m3u8\n", root)
            assert a["status"] == "SEPARATE_AUDIO_RENDITION_REQUIRED", a
            results["separate_audio_rendition_guard"] = "PASS"

            br = process_manifest(base + "range.m3u8", b"#EXTM3U\n#EXT-X-BYTERANGE:10@0\n#EXTINF:4,\nrange.bin\n#EXT-X-BYTERANGE:10\n#EXTINF:4,\nrange.bin\n#EXT-X-ENDLIST\n", root)
            assert br["ok"] and (root / br["file"]).read_bytes() == RANGE_DATA, br
            results["explicit_and_implicit_byte_ranges"] = "PASS"

            denied_variant = process_manifest(
                base + "master403.m3u8",
                b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1000\nforbidden.m3u8\n",
                root)
            assert denied_variant["status"] == "PLAYLIST_HTTP_ERROR" and denied_variant["http_status"] == 403, denied_variant
            results["variant_http_403_classification"] = "PASS"

            denied_segment = process_manifest(
                base + "segment403.m3u8",
                b"#EXTM3U\n#EXTINF:4,\nforbidden.ts\n#EXT-X-ENDLIST\n",
                root)
            assert denied_segment["status"] == "SEGMENT_HTTP_ERROR" and denied_segment["http_status"] == 403, denied_segment
            results["segment_http_403_classification"] = "PASS"

            same = _request_headers(base + "master.m3u8", base + "seg1.ts", {
                "cookie": "session=local-test", "authorization": "Bearer local-test",
                "referer": base + "watch", "sec-fetch-site": "same-origin"})
            assert same.get("cookie") == "session=local-test" and same.get("authorization") == "Bearer local-test", same
            assert "sec-fetch-site" not in same
            results["same_origin_browser_credentials_forwarded"] = "PASS"
            cross = _request_headers(base + "master.m3u8", "https://cdn.invalid/seg.ts", {
                "cookie": "session=local-test", "authorization": "Bearer local-test",
                "referer": base + "watch"})
            assert "cookie" not in cross and "authorization" not in cross and cross.get("referer") == base + "watch", cross
            results["cross_origin_credentials_not_forwarded"] = "PASS"
    finally:
        server.shutdown(); server.server_close()
    return {"result": "PASS", "checks": results}

if __name__ == "__main__":
    import json
    print(json.dumps(run_hls_self_tests(Path.cwd()), indent=2))
