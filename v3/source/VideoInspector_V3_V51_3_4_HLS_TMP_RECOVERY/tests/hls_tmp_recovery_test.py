import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_DOWNLOADER"))
from recover_hls_tmp import recover_folder


def test_recover_complete_unencrypted_hls_tmp_without_redownloading(tmp_path):
    playlist = b"#EXTM3U\n#EXTINF:2,\na.ts\n#EXTINF:2,\nb.ts\n#EXT-X-ENDLIST\n"
    payloads = {"/master.m3u8": playlist, "/a.ts": b"".join(b"\x47" + b"A" * 187 for _ in range(3)),
                "/b.ts": b"".join(b"\x47" + b"B" * 187 for _ in range(3))}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body = payloads.get(self.path)
            if body is None:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        folder = tmp_path / "recover_case"
        tmp = folder / "segments_tmp"
        tmp.mkdir(parents=True)
        (tmp / "segment_00001.bin").write_bytes(payloads["/a.ts"])
        (tmp / "segment_00002.bin").write_bytes(payloads["/b.ts"])
        original_first = (tmp / "segment_00001.bin").read_bytes()
        original_second = (tmp / "segment_00002.bin").read_bytes()
        (folder / "download_result.json").write_text(json.dumps({
            "manifest_url": f"http://127.0.0.1:{server.server_port}/master.m3u8",
            "source": {"video_title": "Recovery fixture"},
            "result": {"status": "DOWNLOAD_FAILED"}
        }), encoding="utf-8")
        recovered = recover_folder(folder)
        assert recovered["status"] == "MERGED_SIGNATURE_VALID"
        output = folder / "Recovery fixture_recovered.ts"
        assert output.read_bytes() == payloads["/a.ts"] + payloads["/b.ts"]
        assert (tmp / "segment_00001.bin").is_file()
        assert (tmp / "segment_00002.bin").is_file()
        assert (tmp / "segment_00001.bin").read_bytes() == original_first
        assert (tmp / "segment_00002.bin").read_bytes() == original_second
    finally:
        server.shutdown()
        server.server_close()
