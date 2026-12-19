import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_DOWNLOADER"))
from download_test import collect_candidates, candidate_title, output_folder_for


def test_episode_metadata_survives_candidate_normalization_and_sets_filename_title():
    payload = {"items": [{
        "url": "https://cdn.example/stream/master.m3u8",
        "category": "MEDIA_MANIFEST",
        "mime": "application/vnd.apple.mpegurl",
        "page_url": "https://mimitv.example/drama/episode/16",
        "episode_id": "EP0016",
        "episode_title": "두번째 시그널 제16회",
        "episode_number": 16,
        "season": 1,
        "episode_url": "https://mimitv.example/drama/episode/16",
        "episode_mapping_status": "DIRECT_PAGE_SCAN",
    }]}
    candidates = collect_candidates(payload)
    assert len(candidates) == 1
    candidate = candidates[0]
    assert candidate["episode_id"] == "EP0016"
    assert candidate["episode_number"] == 16
    assert candidate["season"] == 1
    assert candidate["episode_mapping_status"] == "DIRECT_PAGE_SCAN"
    assert candidate_title(candidate) == "S01E16 - 두번째 시그널 제16회"
    folder, filename_title = output_folder_for(candidate, ROOT / "results" / "analysis_fixture", 1)
    assert filename_title == "S01E16 - 두번째 시그널 제16회"
