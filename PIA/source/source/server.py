from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from datetime import datetime, timezone
import json

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "results" / "raw" / "events.jsonl"
HOST = "127.0.0.1"
PORT = 8765

class Handler(BaseHTTPRequestHandler):
    def _reply(self, code=200, payload=None):
        data = json.dumps(payload or {"ok": True}).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self._reply()

    def do_GET(self):
        if self.path == "/health":
            self._reply(200, {"ok": True, "service": "PIA", "port": PORT})
        else:
            self._reply(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        if self.path != "/event":
            self._reply(404, {"ok": False, "error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 256_000:
                raise ValueError("invalid payload size")
            event = json.loads(self.rfile.read(length).decode("utf-8"))
            event["received_at_utc"] = datetime.now(timezone.utc).isoformat()
            EVENTS.parent.mkdir(parents=True, exist_ok=True)
            with EVENTS.open("a", encoding="utf-8") as f:
                f.write(json.dumps(event, ensure_ascii=False) + "\n")
            self._reply(200, {"ok": True})
        except Exception as exc:
            self._reply(400, {"ok": False, "error": str(exc)})

    def log_message(self, fmt, *args):
        print("[PIA] " + (fmt % args))

if __name__ == "__main__":
    EVENTS.parent.mkdir(parents=True, exist_ok=True)
    print(f"PIA server listening on http://{HOST}:{PORT}")
    print(f"Event log: {EVENTS}")
    try:
        ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nPIA server stopped.")
