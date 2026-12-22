import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"01_ANALYZER"))
sys.path.insert(0,str(ROOT/"02_DOWNLOADER"))

def test_har_export_redacts_and_keeps_request_metadata(tmp_path):
    session=tmp_path/"analysis_1"; (session/"events").mkdir(parents=True)
    (session/"events"/"events_0001.jsonl").write_text(json.dumps({
      "timestamp":"2026-01-01T00:00:00Z","event_type":"REQUEST",
      "data":{"url":"https://cdn.example/video?id=secret","method":"GET",
      "headers":{"Authorization":"Bearer secret","Accept":"video/mp4"},"request_id":"r1"}})+"\n")
    from har_export import export_har
    out,count=export_har(session)
    payload=json.loads(out.read_text())
    assert count==1
    entry=payload["log"]["entries"][0]
    assert entry["request"]["url"].endswith("[REDACTED]")
    assert any(x["name"].lower()=="authorization" and x["value"]=="[REDACTED]" for x in entry["request"]["headers"])

def test_smartmerge_detects_html_error_and_preserves_sources(tmp_path):
    from smart_merge import inspect_fragments
    good=tmp_path/"a.ts"; good.write_bytes(b"\x47"+b"x"*400)
    bad=tmp_path/"b.bin"; bad.write_bytes(b"<html>403 Forbidden</html>")
    rows=inspect_fragments([good,bad])
    assert rows[0]["kind"]=="TS_POSSIBLE"
    assert rows[1]["kind"]=="HTML_ERROR"
    assert good.exists() and bad.exists()

def test_extensionless_media_resource_is_candidate(tmp_path):
    from download_test import looks_like_candidate, normalize_candidate
    item={"url":"https://cdn.example/stream/abc123","resource_type":"media",
          "status_code":206,"content_length":100000,"page_url":"https://kokkok.example/watch"}
    assert looks_like_candidate(item)
    normalized=normalize_candidate(item)
    assert normalized["category"]=="MEDIA_DATA"
    assert normalized["resource_type"]=="media"


def test_raw_event_fallback_recovers_extensionless_media(tmp_path):
    from download_test import _raw_event_media_candidates
    session=tmp_path/"analysis_raw"; session.mkdir()
    rows=[
      {"event_type":"REQUEST","data":{"request_id":"r-1","url":"https://cdn.example/a/opaque?id=token",
       "resource_type":"media","page_url":"https://kokkok.example/watch","frame_url":"https://kokkok.example/player"}},
      {"event_type":"RESPONSE","data":{"request_id":"r-1","url":"https://cdn.example/a/opaque?id=token",
       "status":206,"mime_type":"application/octet-stream","content_length":120000}}
    ]
    (session/"events_0001.jsonl").write_text("\n".join(json.dumps(x) for x in rows),encoding="utf-8")
    candidates=_raw_event_media_candidates(session)
    assert len(candidates)==1
    assert candidates[0]["candidate_origin"]=="RAW_REQUEST_RESPONSE_CORRELATION"
    assert candidates[0]["page_url"]=="https://kokkok.example/watch"
