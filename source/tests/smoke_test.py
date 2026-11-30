import json
import tempfile
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pathlib import Path

from collectors.timeline import TimelineCollector
from collectors.pattern_guard import PatternGuard
from analyze_results import analyze, classify_network


def main():
    with tempfile.TemporaryDirectory() as td:
        session = Path(td) / "session"
        session.mkdir()
        timeline = TimelineCollector(
            "smoke",
            session,
            {"event_chunking": {"enabled": True, "max_bytes": 4096, "max_events": 3}},
        )
        guard = PatternGuard({"repeat_threshold": 2}, timeline)
        for _ in range(5):
            guard.emit_repetition_aware(
                "NETWORK_REQUEST",
                {"url": "https://example.com/video/segment_001.ts", "method": "GET", "page_url": "https://example.com/watch"},
            )
        timeline.emit("NETWORK_REQUEST", {"request_id": "req-test", "url": "https://cdn.example/video/master", "resource_type": "media", "page_url": "https://example.com/watch"})
        timeline.emit("NETWORK_RESPONSE", {"request_id": "req-test", "url": "https://cdn.example/video/master", "status": 200, "content_type": "video/mp4", "content_length": "900000"})
        timeline.emit("NETWORK_REQUEST_FINISHED", {"request_id": "req-test", "url": "https://cdn.example/video/master", "completion_state": "FINISHED"})
        timeline.emit("NETWORK_REQUEST", {"request_id": "req-fail", "url": "https://cdn.example/video/segment_001.png", "resource_type": "image", "page_url": "https://example.com/watch"})
        timeline.emit("NETWORK_REQUEST_FAILED", {"request_id": "req-fail", "url": "https://cdn.example/video/segment_001.png", "failure": "test"})
        timeline.emit(
            "PLAYER_PLAYING",
            {"page_id": "page-1", "frame_id": "frame-1", "player_id": "player-1", "page_url": "https://example.com/watch", "frame_url": "https://example.com/watch", "currentTime": 10, "duration": 100, "src": "blob:https://example.com/x"},
        )
        timeline.close()
        analysis_dir, summary = analyze(session)
        raw_count = sum(1 for f in session.glob("events_*.jsonl") for line in f.open(encoding="utf-8") if line.strip())
        assert raw_count == summary["event_count"]
        assert (session / "sites" / "example.com" / "events_0001.jsonl").exists()
        assert (analysis_dir / "report.html").exists()
        audit = json.loads((analysis_dir / "collection_audit.json").read_text(encoding="utf-8"))
        assert audit["raw_events_preserved"] is True
        manifest = json.loads((session / "events_manifest.json").read_text(encoding="utf-8"))
        assert manifest["total_events"] == summary["event_count"]
        assert len(manifest["site_event_files"]["example.com"]) >= 1
        assert all((session / rel).exists() for rel in manifest["site_event_files"]["example.com"])
        assert audit["finished_requests"] == 1
        assert audit["failed_requests"] == 1
        assert audit["request_state_counts"]["FINISHED"] == 1
        assert audit["request_state_counts"]["FAILED"] == 1
        assert classify_network({"url": "https://cdn.example/path/segment_001.png"})[0] == "MEDIA_SEGMENT"
        assert classify_network({"url": "https://cdn.example/asset.vid", "resource_type": "media"})[0] == "MEDIA_FILE"
        assert classify_network({"url": "https://cdn.example/asset", "content_type": "video/mp4"})[0] == "MEDIA_DATA"
        print("SMOKE TEST PASS")


if __name__ == "__main__":
    main()
