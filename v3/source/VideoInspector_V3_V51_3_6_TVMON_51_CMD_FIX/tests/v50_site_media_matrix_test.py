import json
from pathlib import Path
from site_media_matrix import build_site_media_matrix


def test_five_site_movie_drama_evidence_matrix(tmp_path):
    (tmp_path / "analysis").mkdir()
    events = [
        {"event_type": "PAGE_CREATED", "data": {"page_url": "https://www.cokcok34.com/watch/1"}},
        {"event_type": "PLAYER_OBSERVATION", "data": {"page_url": "https://www.cokcok34.com/watch/1"}},
        {"event_type": "NETWORK_REQUEST", "data": {"page_url": "https://www.mvking19.com/v/1"}},
        {"event_type": "PLAYER_PLAYING", "data": {"page_url": "https://tvmon1.com/drama/1"}},
        {"event_type": "PIA_TAB_CHANGED", "data": {"page_url": "https://tvmon1.com/drama/1", "source": "PIA"}},
    ]
    (tmp_path / "analysis" / "separate_tab_analysis.json").write_text(json.dumps({
        "episode_link_candidates": [{"url": "https://tvmon1.com/drama/ep1", "page_url_at_event": "https://tvmon1.com/drama/1"}]
    }), encoding="utf-8")
    _, result = build_site_media_matrix(tmp_path, events, [
        {"page_url_at_event": "https://www.cokcok34.com/watch/1", "category": "MEDIA_MANIFEST"}
    ])
    by_site = {x["site"]: x for x in result["sites"]}
    assert set(by_site) == {"MIMITV", "COKCOKTV", "MVKING", "TVMON", "AV19"}
    assert by_site["COKCOKTV"]["media_candidates"] == 1
    assert by_site["MVKING"]["network_requests"] == 1
    assert by_site["TVMON"]["pia_events"] == 1
    assert by_site["TVMON"]["episode_link_candidates"] == 1
    assert by_site["MIMITV"]["movie"]["status"] == "NO_EVIDENCE_IN_SESSION"
    assert all(x["download_status"] == "NOT_TESTED_BY_ANALYZER" for x in result["sites"])
