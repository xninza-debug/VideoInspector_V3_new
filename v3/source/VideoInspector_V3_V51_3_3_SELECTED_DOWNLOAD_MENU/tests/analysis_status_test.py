import json
import tempfile
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analyze_results import analyze


def main():
    session = Path(tempfile.mkdtemp(prefix="v20_analysis_status_"))
    events = [
        {"sequence": 1, "timestamp": "2026-12-03T00:00:00+00:00", "event_type": "SESSION_START", "data": {}},
        {"sequence": 2, "timestamp": "2026-12-03T00:00:01+00:00", "event_type": "NETWORK_REQUEST",
         "data": {"request_id": "r1", "url": "https://cdn.example/video.mp4", "method": "GET",
                  "page_id": "p1", "frame_id": "f1", "page_url": "https://site.example/watch", "resource_type": "media"}},
        {"sequence": 3, "timestamp": "2026-12-03T00:00:02+00:00", "event_type": "NETWORK_RESPONSE",
         "data": {"request_id": "r1", "url": "https://cdn.example/video.mp4", "status": 200,
                  "content_type": "video/mp4", "content_length": 1234567, "page_id": "p1", "frame_id": "f1",
                  "page_url": "https://site.example/watch"}},
    ]
    with (session / "events_0001.jsonl").open("w", encoding="utf-8") as stream:
        for event in events:
            stream.write(json.dumps(event) + "\n")
    out, _ = analyze(session)
    status = json.loads((out / "analysis_status.json").read_text(encoding="utf-8"))
    assert status["raw_file_coverage"]["files_found"] == 1
    assert status["raw_file_coverage"]["files_read"] == 1
    assert status["raw_file_coverage"]["parsed_events"] == 3
    item = status["media_summary"]["video_file_details"][0]
    assert item["file_name"] == "video.mp4"
    assert item["size_bytes"] == 1234567
    assert item["actual_file_download_test"] == "NOT_PERFORMED"
    assert "분석 범위 및 완료 상태" in (out / "report.html").read_text(encoding="utf-8")
    assert "원본 JSONL 파일별 읽기 현황" in (out / "report.md").read_text(encoding="utf-8")
    print("ANALYSIS STATUS TEST OK")


if __name__ == "__main__":
    main()
