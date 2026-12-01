import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze_results import analyze


def ev(seq, typ, data, ts="2026-11-30T00:00:00+00:00"):
    return {
        "sequence": seq,
        "timestamp": ts,
        "session_id": "coverage-test",
        "severity": "INFO",
        "event_type": typ,
        "data": data,
    }


def main():
    with tempfile.TemporaryDirectory() as td:
        session = Path(td) / "session"
        session.mkdir()
        events = [
            ev(1, "NETWORK_RESPONSE", {
                "request_id": None,
                "url": "https://cdn.example/stream/segment-001.ts",
                "status": 200,
                "content_type": "video/mp2t",
                "content_length": "120000",
                "page_id": "page-1",
                "frame_id": "frame-1",
            }),
            ev(2, "PLAYER_OBSERVATION", {
                "player_id": "player-1",
                "page_id": "page-1",
                "frame_id": "frame-2",
                "detected_players": ["Plyr"],
            }, "2026-11-30T00:00:01+00:00"),
        ]
        (session / "events_0001.jsonl").write_text(
            "\n".join(json.dumps(x) for x in events) + "\n",
            encoding="utf-8",
        )
        out, summary = analyze(session)
        media = json.loads((out / "media_analysis.json").read_text(encoding="utf-8"))
        audit = json.loads((out / "collection_audit.json").read_text(encoding="utf-8"))

        assert summary["response_only_media_candidates"] == 1
        assert media["items"][0]["correlation_status"] == "RESPONSE_WITHOUT_REQUEST_ID"
        # Different frame ids must not be falsely listed as a matching basis.
        assert "frame_id_match" not in media["items"][0]["player_relation"]["basis"]
        assert audit["collection_quality"] == "REVIEW"
        assert "RESPONSES_WITHOUT_CORRELATED_REQUEST" in audit["audit_flags"]
        assert "quality_scope_note" in audit

    print("ANALYSIS COVERAGE TEST OK")


if __name__ == "__main__":
    main()
