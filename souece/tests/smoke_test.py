import json
import tempfile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from collectors.player_observer import PlayerObserver
from analyze_results import classify_network, analyze


def main():
    # Player list/set regression.
    assert PlayerObserver._players_from_scripts(["https://cdn.example/hls.js"]) == {"Hls.js"}

    # JS/image paths containing "chunk"/"segment" must not become media.
    cat, signals, ext, ct = classify_network({
        "url": "https://cdn.example/player/chunk-123.js",
        "content_type": "application/javascript",
        "resource_type": "script",
    })
    assert cat == "SCRIPT", (cat, signals)

    cat, signals, ext, ct = classify_network({
        "url": "https://cdn.example/images/segment_list_3.png",
        "content_type": "image/png",
        "resource_type": "image",
    })
    assert cat == "IMAGE", (cat, signals)

    # Auxiliary resources must not be promoted by generic media/range hints.
    for url, mime, expected in [
        ("https://cdn.example/font.woff2", "font/woff2", "FONT"),
        ("https://cdn.example/subtitle.vtt", "text/vtt", "SUBTITLE"),
        ("https://cdn.example/style.css", "text/css", "STYLE"),
    ]:
        cat, _, _, _ = classify_network({
            "url": url, "content_type": mime, "resource_type": "media",
            "content_length": "5000000", "content_range": "bytes 0-499/5000",
        })
        assert cat == expected, (url, cat, expected)

    # Strong MP4 evidence should be recognized as media.
    cat, signals, ext, ct = classify_network({
        "url": "https://cdn.example/video/abc",
        "content_type": "video/mp4",
        "resource_type": "media",
        "content_range": "bytes 0-999/1000000",
        "content_length": "1000",
    })
    assert cat == "MEDIA_DATA", (cat, signals)

    with tempfile.TemporaryDirectory() as td:
        session = Path(td) / "session"
        session.mkdir()
        event = {
            "sequence": 1,
            "timestamp": "2026-11-30T00:00:00+00:00",
            "session_id": "test",
            "severity": "INFO",
            "event_type": "NETWORK_REQUEST",
            "data": {
                "request_id": "req-1",
                "url": "https://cdn.example/video/abc",
                "resource_type": "media",
                "page_url": "https://example.com/watch",
            },
        }
        response = {
            "sequence": 2,
            "timestamp": "2026-11-30T00:00:00+00:00",
            "session_id": "test",
            "severity": "INFO",
            "event_type": "NETWORK_RESPONSE",
            "data": {
                "request_id": "req-1",
                "url": "https://cdn.example/video/abc",
                "status": 206,
                "content_type": "video/mp4",
                "content_length": "1000000",
                "content_range": "bytes 0-999999/1000000",
            },
        }
        (session / "events_0001.jsonl").write_text(
            json.dumps(event) + "\n" + json.dumps(response) + "\n",
            encoding="utf-8",
        )
        out, summary = analyze(session)
        media = json.loads((out / "media_analysis.json").read_text(encoding="utf-8"))
        assert media["count"] == 1
        assert media["items"][0]["downloadability"]["candidate"] is True

    print("SMOKE TEST OK")


if __name__ == "__main__":
    main()
