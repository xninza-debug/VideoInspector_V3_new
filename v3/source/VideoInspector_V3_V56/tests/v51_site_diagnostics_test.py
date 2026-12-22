import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01_ANALYZER"))
from site_diagnostics import inspect_session

def test_tvmon_player_without_media_is_reported_as_missing_link(tmp_path):
    (tmp_path/"raw").mkdir()
    (tmp_path/"raw"/"events_0001.jsonl").write_text(
        '{"event_type":"PLAYER_OBSERVATION","data":{"page_url":"https://tvmon1.example/drama/1","player_id":"p1","frame_url":"https://bunny.example/embed"}}\n',encoding="utf-8")
    report=inspect_session(tmp_path)
    assert report["tvmon_media_path_diagnosis"]["result"]=="PLAYER_FOUND_MEDIA_NOT_CAPTURED"

def test_mvking_403_diagnostic_is_explicit_and_non_bypass(tmp_path, monkeypatch):
    import site_diagnostics as sd
    monkeypatch.setattr(sd,"DOWNLOADS",tmp_path/"downloads")
    p=tmp_path/"downloads"/"job"; p.mkdir(parents=True)
    (p/"download_result.json").write_text('{"result":{"http":403},"candidate":{"url":"https://cdn.example/master.m3u8","page_url":"https://mvking.example/watch/1","request_context":{"referer":"https://mvking.example/watch/1","cookie_present":true}}}',encoding="utf-8")
    rows=sd.find_403_reports(tmp_path)
    assert len(rows)==1
    assert rows[0]["diagnostic"]=="HTTP_403_ACCESS_DENIED_OR_SESSION_CONTEXT_MISMATCH"
    assert "인증 우회" in rows[0]["not_attempted"]
