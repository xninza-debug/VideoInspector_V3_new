import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '02_DOWNLOADER'))
sys.path.insert(0, str(ROOT / '04_SHARED' / 'python'))

from download_test import candidate_title, _write_candidate_pipeline_audit
from shutdown_status import ShutdownStatus


def test_episode_title_contains_season_and_episode():
    assert candidate_title({"season": 3, "episode_number": 4, "page_title": "Percy Jackson"}) == "S03E04 - Percy Jackson"


def test_episode_title_contains_episode_when_season_unknown():
    assert candidate_title({"episode_number": 7, "page_title": "Episode title"}) == "E07 - Episode title"


def test_candidate_pipeline_audit_records_acceptance_and_rejection(tmp_path):
    session = tmp_path / "analysis_test"
    analysis = session / "analysis"
    analysis.mkdir(parents=True)
    (session / "events_0001.jsonl").write_text(
        json.dumps({"type": "response", "data": {"url": "https://cdn.example/video.m3u8"}}) + "\n",
        encoding="utf-8",
    )
    payload = {
        "candidates": [
            {"url": "https://cdn.example/video.m3u8", "mime": "application/vnd.apple.mpegurl"},
            {"url": "https://cdn.example/opaque", "mime": "text/plain"},
        ]
    }
    out, audit = _write_candidate_pipeline_audit(session, payload, [], reason="no candidate after merge")
    saved = json.loads(out.read_text(encoding="utf-8"))
    assert saved["analysis_objects_with_url"] == 2
    assert saved["analysis_objects_passing_candidate_rule"] == 1
    assert saved["raw_event_count"] == 1
    assert audit["not_available_reason"] == "no candidate after merge"


def test_shutdown_status_reports_elapsed_and_stage(capsys):
    reporter = ShutdownStatus("Enter 정상 종료")
    reporter.start()
    reporter.stage("RAW 저장", "flush")
    result = reporter.finish("완료")
    output = capsys.readouterr().out
    assert "종료 요청 접수" in output
    assert "RAW 저장" in output
    assert result["final_status"] == "완료"
    assert result["elapsed_seconds"] >= 0
