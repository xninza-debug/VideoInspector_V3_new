import json
from pathlib import Path
import download_test


def test_downloader_aggregates_candidates_from_multiple_tvmon_analysis_runs(tmp_path, monkeypatch):
    results = tmp_path / "results"
    downloads = tmp_path / "downloads"
    monkeypatch.setattr(download_test, "RESULTS_ROOT", results)
    monkeypatch.setattr(download_test, "DOWNLOADS_ROOT", downloads)
    for session_name, url in (
        ("analysis_tvmon_20261218_100000_a1", "https://cdn.example/a/master.m3u8"),
        ("analysis_tvmon_20261218_101000_b2", "https://cdn.example/b/master.m3u8"),
    ):
        analysis = results / session_name / "analysis"
        analysis.mkdir(parents=True)
        (analysis / "media_analysis.json").write_text(json.dumps({
            "candidates": [{"id": session_name, "url": url, "category": "MEDIA_MANIFEST",
                            "mime": "application/vnd.apple.mpegurl", "http": 200,
                            "page_url": "https://tvmon.example/watch/episode"}]
        }), encoding="utf-8")
    _, usable, skipped, candidates = download_test._load_all_session_candidates()
    assert len(usable) == 2
    assert not skipped
    assert {x["url"] for x in candidates} == {
        "https://cdn.example/a/master.m3u8", "https://cdn.example/b/master.m3u8"
    }
