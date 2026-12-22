import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "01_ANALYZER"))
sys.path.insert(0, str(ROOT / "04_SHARED" / "python"))
sys.path.insert(0, str(ROOT / "02_DOWNLOADER"))
import download_test

def test_tvmon_manifest_candidate_is_accepted_by_download_manager():
    candidate = {
        "id": "TVMON_abcd1234", "candidate": "TVMON_abcd1234",
        "url": "https://cdn.example/master.m3u8", "category": "MEDIA_MANIFEST",
        "http": 200, "mime": "application/vnd.apple.mpegurl",
        "downloadability": "OBSERVED_MEDIA_REQUEST",
        "request_context": {"referer": "https://tvmon.example/watch", "origin": "https://tvmon.example"},
    }
    assert download_test.looks_like_candidate(candidate)
    normalized = download_test.normalize_candidate(candidate)
    assert normalized["url"].endswith("master.m3u8")
    assert normalized["request_context"]["referer"] == "https://tvmon.example/watch"
