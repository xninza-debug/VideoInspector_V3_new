import json
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

import separate_tab_analyzer
from download_test import normalize_candidate, build_headers, download_direct_with_ranges
from quality_center import build_quality_report
from dash_downloader import download_dash


def test_separate_tab_scan_script_is_valid_javascript():
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js not installed; browser runtime test remains external")
    script = separate_tab_analyzer.SCAN_SCRIPT
    check = "new Function('return (' + " + repr(script) + " + ')')"
    proc = subprocess.run([node, "-e", check], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr


def test_candidate_keeps_request_context_and_safe_headers():
    observed = {
        "referer": "https://player.example/watch/1",
        "origin": "https://player.example",
        "user_agent": "Mozilla/5.0 test-agent",
        "accept": "video/mp4,*/*",
        "cookie_present": True,
        "cookie_names": ["session"],
    }
    candidate = normalize_candidate({
        "url": "https://cdn.example/video.mp4", "mime": "video/mp4",
        "request_context": observed, "request_id": "req-123",
        "frame_url": "https://player.example/frame",
    })
    assert candidate["request_context"] == observed
    assert candidate["request_id"] == "req-123"
    headers = build_headers(candidate["url"], candidate)
    assert headers["Referer"] == observed["referer"]
    assert headers["Origin"] == observed["origin"]
    assert headers["User-Agent"] == observed["user_agent"]
    assert headers["Accept"] == observed["accept"]
    assert "Cookie" not in headers and "Authorization" not in headers


def test_quality_zero_separate_tab_is_not_pass(tmp_path):
    analysis = tmp_path / "analysis"
    analysis.mkdir()
    (analysis / "summary.json").write_text(json.dumps({"event_count": 0}), encoding="utf-8")
    (analysis / "media_analysis.json").write_text(json.dumps({"items": []}), encoding="utf-8")
    (analysis / "collection_audit.json").write_text(json.dumps({"collection_quality": "UNKNOWN"}), encoding="utf-8")
    (analysis / "analysis_status.json").write_text(json.dumps({}), encoding="utf-8")
    (analysis / "separate_tab_analysis.json").write_text(json.dumps({
        "summary": {"video_frame_candidates": 0, "tabs_opened": 0,
                    "playback_observations": 0, "playing_observations": 0},
        "event_counts": {"SEPARATE_TAB_SCAN_FAILED": 2},
        "episode_link_candidates": []
    }), encoding="utf-8")
    report = build_quality_report(analysis)
    checks = {x["check"]: x["status"] for x in report["checks"]}
    assert checks["독립 탭 프레임 스캔"] == "FAIL"
    assert checks["적응형 별도 탭 전환"] == "REVIEW"
    assert checks["별도 탭 실제 재생 진행 확인"] == "NOT_APPLICABLE"
    assert checks["미디어 후보 목록 확인"] == "REVIEW"


class _DashHandler(BaseHTTPRequestHandler):
    payloads = {}
    def do_GET(self):
        body = self.payloads.get(self.path)
        if body is None:
            self.send_response(404); self.end_headers(); return
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *args):
        pass


@pytest.fixture
def dash_server():
    _DashHandler.payloads = {
        "/movie.mpd": b'''<MPD type="static" mediaPresentationDuration="PT4S">
          <Period><AdaptationSet contentType="video" mimeType="video/mp4">
          <Representation id="v1" bandwidth="1000" width="640" height="360">
          <SegmentTemplate timescale="1" duration="2" startNumber="1"
             initialization="init-$RepresentationID$.mp4"
             media="chunk-$Number%03d$.m4s"/>
          </Representation></AdaptationSet></Period></MPD>''',
        "/init-v1.mp4": b"\x00\x00\x00\x18ftypisom" + b"\x00" * 20,
        "/chunk-001.m4s": b"\x00\x00\x00\x08moof" + b"\x00" * 8,
        "/chunk-002.m4s": b"\x00\x00\x00\x08moof" + b"\x00" * 8,
        "/protected.mpd": b'''<MPD type="static" mediaPresentationDuration="PT4S">
          <ContentProtection schemeIdUri="urn:uuid:test"/>
          <Period><AdaptationSet contentType="video"><Representation id="v1">
          <BaseURL>init-v1.mp4</BaseURL></Representation></AdaptationSet></Period></MPD>'''
    }
    server = ThreadingHTTPServer(("127.0.0.1", 0), _DashHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown(); thread.join(); server.server_close()


def test_dash_segment_template_download(tmp_path, dash_server):
    out = tmp_path / "dash"
    result = download_dash(dash_server + "/movie.mpd", "test", out, "sample")
    assert result["result"]["status"] == "DOWNLOAD_SUCCESS", result
    assert result["result"]["tracks_downloaded"] == 1
    output = Path(result["result"]["output_path"][0])
    assert output.exists() and output.stat().st_size > 0


def test_dash_content_protection_stops_without_decryption(tmp_path, dash_server):
    result = download_dash(dash_server + "/protected.mpd", "test", tmp_path, "protected")
    assert result["result"]["status"] == "DASH_CONTENT_PROTECTION_INDICATED"
    assert "No key/license retrieval" in result["result"]["error"]


class _RangeHandler(BaseHTTPRequestHandler):
    payload = b""
    def do_GET(self):
        raw = self.headers.get("Range")
        if raw:
            import re
            match = re.fullmatch(r"bytes=(\d+)-(\d+)", raw)
            if not match:
                self.send_response(416); self.end_headers(); return
            start, end = map(int, match.groups())
            end = min(end, len(self.payload)-1)
            body = self.payload[start:end+1]
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{len(self.payload)}")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body); return
        self.send_response(200)
        self.send_header("Content-Length", str(len(self.payload)))
        self.end_headers(); self.wfile.write(self.payload)
    def log_message(self, *args):
        pass


@pytest.fixture
def range_server():
    _RangeHandler.payload = bytes((i % 251 for i in range(8 * 1024 * 1024)))
    server = ThreadingHTTPServer(("127.0.0.1", 0), _RangeHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}", _RangeHandler.payload
    finally:
        server.shutdown(); thread.join(); server.server_close()


def test_http_range_resume_reuses_verified_complete_part(tmp_path, range_server):
    url, expected = range_server
    destination = tmp_path / "video.mp4"
    part_dir = tmp_path / (destination.name + ".ranges_tmp")
    part_dir.mkdir()
    import hashlib
    from download_test import MAX_PARALLEL_RANGES
    total = len(expected)
    part_size = (total + MAX_PARALLEL_RANGES - 1) // MAX_PARALLEL_RANGES
    first = part_dir / "part_00.bin"
    first.write_bytes(expected[:part_size])
    (part_dir / "resume.json").write_text(json.dumps({
        "url_sha256": hashlib.sha256(url.encode("utf-8")).hexdigest(),
        "total_size": total,
    }), encoding="utf-8")
    result = download_direct_with_ranges(url, destination, {})
    assert result["resumed_parts"] == 1
    assert result["bytes"] == total
    assert destination.read_bytes() == expected
