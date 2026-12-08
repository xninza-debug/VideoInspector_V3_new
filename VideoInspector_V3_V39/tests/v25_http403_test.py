from pathlib import Path
import sys, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hls_downloader import download_hls

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(403); self.end_headers(); self.wfile.write(b"Forbidden")
    def log_message(self, *args): pass
server = HTTPServer(("127.0.0.1", 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
try:
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        url = f"http://127.0.0.1:{server.server_port}/master.m3u8"
        result = download_hls(url, "blocked", Path(tmp), "test")
        assert result["result"]["status"] == "DOWNLOAD_BLOCKED", result
        assert "HTTP 403" in result["result"]["error"]
        assert "접근 거부" in result["result"]["diagnosis"]
finally:
    server.shutdown(); thread.join(timeout=2)
print("V25 HTTP 403 diagnosis test OK")
