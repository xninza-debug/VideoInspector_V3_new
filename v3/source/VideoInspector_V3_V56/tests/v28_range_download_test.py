import importlib.util
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("download_test_v28", ROOT / "02_DOWNLOADER" / "download_test.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

DATA = bytes((i % 251 for i in range(2 * 1024 * 1024 + 123)))
RANGES = []

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        raw = self.headers.get("Range")
        if raw:
            RANGES.append(raw)
            left, right = raw.replace("bytes=", "").split("-")
            start, end = int(left), int(right)
            body = DATA[start:end + 1]
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{len(DATA)}")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(200)
            self.send_header("Content-Length", str(len(DATA)))
            self.end_headers()
            self.wfile.write(DATA)
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
try:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "parallel.bin"
        result = module.download_direct_with_ranges(
            f"http://127.0.0.1:{server.server_port}/video.mp4",
            target, {"User-Agent": "test"}, timeout=10
        )
        assert target.read_bytes() == DATA
        assert result["mode"] == "parallel-range"
        assert result["connections"] == 8
        assert len(RANGES) == 9  # one-byte capability probe + eight parts
finally:
    server.shutdown()
    thread.join(timeout=2)
    server.server_close()

print("V28 eight-range direct download test: OK")
