import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from hybrid_merge import build_hybrid_bundle


def test_hybrid_merge_keeps_pia_and_analyzer_events(tmp_path):
    started = datetime.now(timezone.utc)
    ended = started + timedelta(minutes=1)
    run = tmp_path / "results" / "PIA" / "PIA_test"
    (run / "RAW").mkdir(parents=True)
    (run / "RAW" / "events.jsonl").write_text(json.dumps({"type":"tab_created","at":started.isoformat()}) + "\n", encoding="utf-8")
    session = tmp_path / "results" / "analysis_test"
    session.mkdir(parents=True)
    (session / "session_manifest.json").write_text(json.dumps({"started_at": started.isoformat()}), encoding="utf-8")
    (session / "events_0001.jsonl").write_text(json.dumps({"timestamp":ended.isoformat(),"event_type":"SESSION_END"}) + "\n", encoding="utf-8")
    result = build_hybrid_bundle(tmp_path, run, started, ended)
    assert result["pia_event_count"] == 1
    assert result["v3_event_count"] == 1
    merged = run / "HYBRID" / "combined_events.jsonl"
    assert merged.exists()
    rows = [json.loads(x) for x in merged.read_text(encoding="utf-8").splitlines()]
    assert {x["source_module"] for x in rows} == {"PIA", "V3_FULL"}


def test_hybrid_reports_evidence_based_cross_module_correlation(tmp_path):
    started = datetime.now(timezone.utc)
    ended = started + timedelta(minutes=1)
    run = tmp_path / "results" / "PIA" / "PIA_corr"
    (run / "RAW").mkdir(parents=True)
    pia = {
        "type": "tab_updated", "at": (started + timedelta(seconds=10)).isoformat(),
        "data": {"page_url": "https://example.test/watch/1?from=pia", "target_id": "target-7", "frame_id": "frame-2"}
    }
    (run / "RAW" / "events.jsonl").write_text(json.dumps(pia) + "\n", encoding="utf-8")
    session = tmp_path / "results" / "analysis_corr"
    session.mkdir(parents=True)
    (session / "session_manifest.json").write_text(json.dumps({"started_at": started.isoformat()}), encoding="utf-8")
    v3 = {
        "timestamp": (started + timedelta(seconds=12)).isoformat(), "event_type": "PLAYER_OBSERVATION",
        "data": {"page_url": "https://example.test/watch/1", "target_id": "target-7", "frame_id": "frame-2"}
    }
    (session / "events_0001.jsonl").write_text(json.dumps(v3) + "\n", encoding="utf-8")
    result = build_hybrid_bundle(tmp_path, run, started, ended)
    corr = result["cross_module_correlation"]
    assert corr["same_page_pair_count"] == 1
    assert corr["same_page_within_5_seconds_count"] == 1
    assert corr["events_with_exact_identifier_match"] == 1
    analysis = json.loads((run / "ANALYSIS" / "hybrid_analysis.json").read_text(encoding="utf-8"))
    assert "identity_warning" in analysis["cross_module_correlation"]
