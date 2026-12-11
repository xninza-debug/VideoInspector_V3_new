import builtins
import pytest

import download_test as dt


def _candidate(name, url):
    return {"id": name, "url": url, "mime": "video/mp4",
            "title": name, "page_title": name, "site": "test.example"}


def test_multi_exclusion_selects_remaining_and_marks_excluded(monkeypatch):
    rows = [_candidate(f"c{i}", f"https://cdn.example/{i}.mp4") for i in range(1, 6)]
    answers = iter(["3", "2,3,5"])
    monkeypatch.setattr(builtins, "input", lambda _prompt="": next(answers))
    selected, eligible, excluded = dt.choose_action(rows, include_excluded=True)
    assert [x["id"] for x in selected] == ["c1", "c4"]
    assert [x["id"] for x in eligible] == ["c1", "c2", "c3", "c4", "c5"]
    assert [x["id"] for x in excluded] == ["c2", "c3", "c5"]


def test_multi_exclusion_legacy_return_shape(monkeypatch):
    rows = [_candidate(f"c{i}", f"https://cdn.example/{i}.mp4") for i in range(1, 4)]
    answers = iter(["3", "2"])
    monkeypatch.setattr(builtins, "input", lambda _prompt="": next(answers))
    selected, eligible = dt.choose_action(rows)
    assert [x["id"] for x in selected] == ["c1", "c3"]


def test_cancel_event_is_cooperative():
    dt._CANCEL_EVENT.set()
    with pytest.raises(dt.DownloadCancelled):
        dt._check_cancelled()
    dt._CANCEL_EVENT.clear()


def test_progress_state_does_not_deadlock_or_leak():
    dt._progress_reset("test.bin", 100)
    dt._progress_add(25, 100, "TEST")
    assert dt._progress_reset.state["bytes"] == 25
    dt._progress_finish()
    assert dt._progress_reset.state is None


def test_hls_cookie_bridge_is_scoped_and_not_persisted():
    import hls_downloader as hls
    hls.set_runtime_cookie_provider(lambda url: "session=ephemeral" if "cdn.example" in url else "")
    try:
        headers = hls._headers("https://cdn.example/video.m3u8")
        assert headers["Cookie"] == "session=ephemeral"
        assert "Cookie" not in hls._headers("https://other.example/video.m3u8")
    finally:
        hls.set_runtime_cookie_provider(None)


def test_hls_cancel_checker_raises():
    import hls_downloader as hls
    hls.set_runtime_cancel_checker(lambda: True)
    try:
        with pytest.raises(hls.DownloadCancelled):
            hls._check_cancelled()
    finally:
        hls.set_runtime_cancel_checker(None)


def test_dash_cancel_checker_raises():
    import dash_downloader as dash
    dash.set_runtime_cancel_checker(lambda: True)
    try:
        with pytest.raises(dash.DownloadCancelled):
            dash._check_cancelled()
    finally:
        dash.set_runtime_cancel_checker(None)


def test_direct_transfer_cancels_during_streaming(tmp_path):
    import threading
    import time
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    payload = b"x" * (8 * 1024 * 1024)

    class SlowHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            try:
                for offset in range(0, len(payload), 64 * 1024):
                    self.wfile.write(payload[offset:offset + 64 * 1024])
                    self.wfile.flush()
                    time.sleep(0.03)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self, *_args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), SlowHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    errors = []

    def worker():
        try:
            dt.download_direct_with_ranges(
                f"http://127.0.0.1:{server.server_port}/stream.bin",
                tmp_path / "stream.bin", {}, timeout=12
            )
        except Exception as exc:
            errors.append(exc)

    download_thread = threading.Thread(target=worker)
    try:
        download_thread.start()
        time.sleep(0.2)
        dt._CANCEL_EVENT.set()
        download_thread.join(timeout=4)
        assert not download_thread.is_alive(), "cooperative cancellation did not return promptly"
        assert errors and isinstance(errors[0], dt.DownloadCancelled)
    finally:
        dt._CANCEL_EVENT.clear()
        server.shutdown()
        thread.join(timeout=2)
        server.server_close()


def test_quality_dashboard_includes_user_exclusions(tmp_path):
    import json
    from quality_center import build_quality_report

    session = tmp_path / "results" / "analysis_fixture"
    analysis = session / "analysis"
    analysis.mkdir(parents=True)
    (analysis / "summary.json").write_text(json.dumps({"event_count": 0}), encoding="utf-8")
    (analysis / "media_analysis.json").write_text(json.dumps({"items": []}), encoding="utf-8")
    (analysis / "collection_audit.json").write_text(json.dumps({"collection_quality": "UNKNOWN"}), encoding="utf-8")
    (analysis / "analysis_status.json").write_text(json.dumps({}), encoding="utf-8")

    downloads = tmp_path / "downloads"
    batch_dir = downloads / "_batches"
    batch_dir.mkdir(parents=True)
    (batch_dir / "download_batch_fixture.json").write_text(json.dumps({
        "schema": "VideoInspector V3 download batch summary v42",
        "sessions_scanned": ["analysis_fixture"],
        "batch_number": 1,
        "candidate_count": 2,
        "excluded_by_user_count": 1,
        "success_count": 1,
        "other_or_failed_count": 0,
        "items": [{"status": "SKIPPED_BY_USER"}, {"status": "DOWNLOAD_SUCCESS"}],
    }), encoding="utf-8")

    report = build_quality_report(analysis, downloads)
    assert report["summary"]["download_batch_count"] == 1
    assert report["summary"]["download_batch_status_counts"]["SKIPPED_BY_USER"] == 1
    dashboard = (analysis / "quality_dashboard.html").read_text(encoding="utf-8")
    assert "SKIPPED_BY_USER" in dashboard
