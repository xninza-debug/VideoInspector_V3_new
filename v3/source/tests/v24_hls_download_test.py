from pathlib import Path
import sys, threading, tempfile
from http.server import BaseHTTPRequestHandler, HTTPServer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import download_test as dt
from hls_downloader import parse_media_playlist

# Candidate discovery works from MIME/category even when the URL has no extension.
found = dt.collect_candidates({"items": [{
    "url": "https://cdn.example/stream?id=123",
    "category": "MEDIA_MANIFEST",
    "content_type": "application/vnd.apple.mpegurl",
    "downloadability": {"status": "MANIFEST_CANDIDATE"},
    "player_relation": {"confidence": "CONFIRMED"},
}]})
assert len(found) == 1 and dt.candidate_kind(found[0]) == "HLS_MANIFEST", found

# Correctly parse CRLF, master variants, ENDLIST and byte ranges.
parsed = parse_media_playlist(
    "#EXTM3U\r\n#EXTINF:4,\r\nseg.ts\r\n#EXT-X-ENDLIST\r\n",
    "http://example.test/a/list.m3u8",
)
assert parsed["endlist"] and parsed["segments"][0]["url"].endswith("/a/seg.ts")

ts1 = bytes([0x47]) + b"A" * 187
ts2 = bytes([0x47]) + b"B" * 187
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
aes_key = bytes(range(16))
aes_iv = bytes(range(16, 32))
padder = padding.PKCS7(128).padder()
aes_plain = padder.update(ts1) + padder.finalize()
encryptor = Cipher(algorithms.AES(aes_key), modes.CBC(aes_iv)).encryptor()
aes_cipher = encryptor.update(aes_plain) + encryptor.finalize()
FILES = {
    "/master.m3u8": b"#EXTM3U\r\n#EXT-X-STREAM-INF:BANDWIDTH=500000\r\nlow.m3u8\r\n#EXT-X-STREAM-INF:BANDWIDTH=1500000\r\nmedia.m3u8\r\n",
    "/low.m3u8": b"#EXTM3U\r\n#EXTINF:4,\r\nlow.ts\r\n#EXT-X-ENDLIST\r\n",
    "/media.m3u8": b"#EXTM3U\r\n#EXT-X-TARGETDURATION:4\r\n#EXTINF:4,\r\nseg1.ts\r\n#EXTINF:4,\r\nseg2.ts\r\n#EXT-X-ENDLIST\r\n",
    "/seg1.ts": ts1,
    "/seg2.ts": ts2,
    "/encrypted.m3u8": b'#EXTM3U\r\n#EXT-X-MEDIA-SEQUENCE:7\r\n#EXT-X-KEY:METHOD=AES-128,URI="key.bin",IV=0x101112131415161718191a1b1c1d1e1f\r\n#EXTINF:4,\r\nencrypted-seg.ts\r\n#EXT-X-ENDLIST\r\n',
    "/key.bin": aes_key,
    "/encrypted-seg.ts": aes_cipher,
    "/live.m3u8": b"#EXTM3U\r\n#EXTINF:4,\r\nseg1.ts\r\n",
    "/range.m3u8": b"#EXTM3U\r\n#EXTINF:4,\r\n#EXT-X-BYTERANGE:188@0\r\nrange.bin\r\n#EXTINF:4,\r\n#EXT-X-BYTERANGE:188@188\r\nrange.bin\r\n#EXT-X-ENDLIST\r\n",
    "/range.bin": ts1 + ts2,
    "/fmp4.m3u8": b'#EXTM3U\r\n#EXT-X-MAP:URI="init.mp4"\r\n#EXTINF:4,\r\nfrag.m4s\r\n#EXT-X-ENDLIST\r\n',
    "/init.mp4": b"\x00\x00\x00\x18ftypisom\x00\x00\x00\x00",
    "/frag.m4s": b"\x00\x00\x00\x10moof\x00\x00\x00\x08mdat",
    "/audio-master.m3u8": b'#EXTM3U\r\n#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID="aud",NAME="audio",URI="audio.m3u8"\r\n#EXT-X-STREAM-INF:BANDWIDTH=1000000,AUDIO="aud"\r\nmedia.m3u8\r\n',
}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = FILES.get(self.path)
        if body is None:
            self.send_response(404); self.end_headers(); return
        range_header = self.headers.get("Range")
        if range_header:
            import re
            match = re.fullmatch(r"bytes=(\d+)-(\d+)", range_header)
            if not match:
                self.send_response(416); self.end_headers(); return
            start, end = int(match.group(1)), int(match.group(2))
            selected = body[start:end + 1]
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{start + len(selected) - 1}/{len(body)}")
            self.send_header("Content-Length", str(len(selected)))
            self.end_headers(); self.wfile.write(selected); return
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def log_message(self, *args): pass

server = HTTPServer(("127.0.0.1", 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
try:
    with tempfile.TemporaryDirectory() as tmp:
        dt.DOWNLOADS_ROOT = Path(tmp)
        base = f"http://127.0.0.1:{server.server_port}"
        candidate = {"url": base + "/master.m3u8", "id": "hls-test", "mime": "application/vnd.apple.mpegurl"}
        result = dt.download_hls_candidate(candidate, Path("analysis_test"))
        assert result["result"]["status"] == "DOWNLOAD_SUCCESS", result
        assert result["result"]["segments_downloaded"] == 2
        output = Path(result["result"]["output_path"])
        assert output.read_bytes() == ts1 + ts2

        ranged = dt.download_hls_candidate(
            {"url": base + "/range.m3u8", "id": "range", "mime": "application/vnd.apple.mpegurl"},
            Path("analysis_test"),
        )
        assert ranged["result"]["status"] == "DOWNLOAD_SUCCESS", ranged
        assert Path(ranged["result"]["output_path"]).read_bytes() == ts1 + ts2

        fmp4 = dt.download_hls_candidate(
            {"url": base + "/fmp4.m3u8", "id": "fmp4", "mime": "application/vnd.apple.mpegurl"},
            Path("analysis_test"),
        )
        assert fmp4["result"]["status"] == "DOWNLOAD_SUCCESS", fmp4
        assert Path(fmp4["result"]["output_path"]).suffix == ".mp4"

        audio = dt.download_hls_candidate(
            {"url": base + "/audio-master.m3u8", "id": "audio", "mime": "application/vnd.apple.mpegurl"},
            Path("analysis_test"),
        )
        assert audio["result"]["status"] == "SEPARATE_AUDIO_RENDITION_REQUIRED", audio

        encrypted = dt.download_hls_candidate(
            {"url": base + "/encrypted.m3u8", "id": "encrypted", "mime": "application/vnd.apple.mpegurl"},
            Path("analysis_test"),
        )
        assert encrypted["result"]["status"] == "DOWNLOAD_SUCCESS", encrypted
        assert encrypted["result"]["aes128_decryption_used"] is True
        assert encrypted["result"]["key_audit"][0]["key_bytes_persisted"] is False
        assert Path(encrypted["result"]["output_path"]).read_bytes() == ts1

        live = dt.download_hls_candidate(
            {"url": base + "/live.m3u8", "id": "live", "mime": "application/vnd.apple.mpegurl"},
            Path("analysis_test"),
        )
        assert live["result"]["status"] == "LIVE_OR_INCOMPLETE_PLAYLIST", live
finally:
    server.shutdown()
    thread.join(timeout=2)
print("V24 HLS integration tests OK")
