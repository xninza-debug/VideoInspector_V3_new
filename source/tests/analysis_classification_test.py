import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze_results import analyze, classify_network


def ev(seq, typ, data, ts="2026-12-01T10:00:00+00:00"):
    return {
        "sequence": seq,
        "timestamp": ts,
        "session_id": "classification-test",
        "severity": "INFO",
        "event_type": typ,
        "data": data,
    }


def main():
    cases = [
        ("https://cdn.example/fonts/site.woff2", "font/woff2", "media", "FONT"),
        ("https://cdn.example/css/site.css", "text/css", "media", "STYLE"),
        ("https://cdn.example/subs/movie.vtt", "text/vtt", "media", "SUBTITLE"),
        ("https://cdn.example/img/sprite.jpg", "image/jpeg", "media", "IMAGE"),
        ("https://cdn.example/banner/opaque", "application/octet-stream", "image", "IMAGE"),
        ("https://cdn.example/seg/seg-001.ts", "video/mp2t", "media", "MEDIA_SEGMENT"),
        ("https://cdn.example/video/movie", "video/mp4", "media", "MEDIA_DATA"),
    ]
    for url, mime, resource, expected in cases:
        actual = classify_network({
            "url": url,
            "content_type": mime,
            "resource_type": resource,
            "content_length": "5000000",
            "content_range": "bytes 0-4999999/5000000",
        })[0]
        assert actual == expected, (url, actual, expected)

    with tempfile.TemporaryDirectory() as td:
        session = Path(td) / "session"
        session.mkdir()
        events = []
        seq = 1
        # Player state is context for the player, not a claim about each file's duration.
        events.append(ev(seq, "PLAYER_PLAYING", {
            "player_id": "player-1", "page_id": "page-1", "frame_id": "frame-1",
            "page_url": "https://watch.example/movie", "duration": 240,
            "media_role": "VIDEO", "currentTime": 10,
        }))
        seq += 1
        resources = [
            ("https://cdn.example/video/movie.mp4", "video/mp4", "MEDIA_FILE", 1_000_000),
            ("https://cdn.example/seg/seg-001.ts", "video/mp2t", "MEDIA_SEGMENT", 120_000),
            ("https://cdn.example/subs/movie.vtt", "text/vtt", "SUBTITLE", 8_000),
        ]
        for i, (url, mime, _expected, size) in enumerate(resources, start=1):
            rid = f"r{i}"
            events.append(ev(seq, "NETWORK_REQUEST", {
                "request_id": rid, "url": url, "method": "GET", "resource_type": "media",
                "page_id": "page-1", "frame_id": "frame-1",
                "page_url": "https://watch.example/movie",
                "page_title": "Example Movie - Watch",
                "headers": {"content-disposition": 'inline; filename="movie-final.mp4"'} if url.endswith(".mp4") else {},
            }, f"2026-12-01T10:00:0{i}+00:00"))
            seq += 1
            events.append(ev(seq, "NETWORK_RESPONSE", {
                "request_id": rid, "url": url, "status": 200,
                "content_type": mime, "content_length": str(size),
                "page_id": "page-1", "frame_id": "frame-1",
                "page_url": "https://watch.example/movie",
                "page_title": "Example Movie - Watch",
                "headers": {"content-disposition": 'inline; filename="movie-final.mp4"'} if url.endswith(".mp4") else {},
            }, f"2026-12-01T10:00:0{i}+00:00"))
            seq += 1
        (session / "events_0001.jsonl").write_text(
            "\n".join(json.dumps(x) for x in events) + "\n", encoding="utf-8"
        )
        out, summary = analyze(session)
        media = json.loads((out / "media_analysis.json").read_text(encoding="utf-8"))
        inventory = json.loads((out / "resource_inventory.json").read_text(encoding="utf-8"))
        by_url = {x["url"]: x for x in media["items"]}
        mp4 = by_url["https://cdn.example/video/movie.mp4"]
        assert mp4["playback"]["player_context_duration_seconds"] == 240
        assert "duration_seconds" not in mp4["playback"]
        assert mp4["resource_file_name"] == "movie-final.mp4"
        assert mp4["site_relation"]["page_title"] == "Example Movie - Watch"
        assert mp4["site_relation"]["page_url"] == "https://watch.example/movie"
        assert mp4["ad_review"]["possible_ad"] is True  # media payload <2 MB review only
        assert "https://cdn.example/seg/seg-001.ts" in by_url
        assert by_url["https://cdn.example/seg/seg-001.ts"]["ad_review"]["possible_ad"] is False
        assert "https://cdn.example/subs/movie.vtt" not in by_url
        assert inventory["count"] == 3
        assert inventory["category_counts"]["SUBTITLE"] == 1
        assert summary["resource_inventory_count"] == 3

    print("ANALYSIS CLASSIFICATION TEST OK")


if __name__ == "__main__":
    main()
