import hashlib
import json
import time
from pathlib import Path
from mitmproxy import http

OUT_DIR = Path(__import__("os").environ.get("V3_CAPTURE_DIR", "recordings/proxy_capture"))
BODY_DIR = OUT_DIR / "bodies"
LOG_FILE = OUT_DIR / "captures.jsonl"

BODY_DIR.mkdir(parents=True, exist_ok=True)
MAX_SAVE_BYTES = 5 * 1024 * 1024  # Maximum response-body file size (5 MiB)


class PageRecorder:
    def response(self, flow: http.HTTPFlow) -> None:
        req = flow.request
        res = flow.response
        if res is None:
            return

        content = res.content or b""
        sha256 = hashlib.sha256(content).hexdigest()
        content_type = res.headers.get("content-type", "")

        body_rel_path = None
        if 0 < len(content) <= MAX_SAVE_BYTES and any(
            k in content_type.lower() for k in ("html", "json", "javascript", "text", "xml")
        ):
            ext = ".bin"
            ct = content_type.lower()
            if "html" in ct:
                ext = ".html"
            elif "json" in ct:
                ext = ".json"
            elif "javascript" in ct:
                ext = ".js"
            elif "xml" in ct:
                ext = ".xml"
            body_file = BODY_DIR / f"{sha256[:16]}{ext}"
            if not body_file.exists():
                body_file.write_bytes(content)
            body_rel_path = str(body_file.relative_to(OUT_DIR))

        request_header_names = sorted(str(k).lower() for k in req.headers.keys())
        response_header_names = sorted(str(k).lower() for k in res.headers.keys())
        cookie_header = req.headers.get("cookie", "")
        cookie_names = sorted({part.split("=", 1)[0].strip() for part in cookie_header.split(";")
                               if "=" in part and part.split("=", 1)[0].strip()})
        record = {
            "ts": time.time(),
            "method": req.method,
            "url": req.pretty_url,
            "host": req.pretty_host,
            "status": res.status_code,
            "content_type": content_type,
            "size": len(content),
            "sha256": sha256,
            "body_file": body_rel_path,
            "request_header_names": request_header_names,
            "response_header_names": response_header_names,
            "cookie_present": bool(cookie_header),
            "cookie_names": cookie_names,
            "authorization_present": bool(req.headers.get("authorization")),
            "referer_present": bool(req.headers.get("referer")),
            "origin_present": bool(req.headers.get("origin")),
        }

        with LOG_FILE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


addons = [PageRecorder()]