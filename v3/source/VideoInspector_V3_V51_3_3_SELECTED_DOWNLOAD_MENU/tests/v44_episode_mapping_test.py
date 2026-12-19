import json
from pathlib import Path
from episode_manager import attach_episode_metadata, write_episode_catalog


def test_episode_url_maps_to_observed_media_page(tmp_path):
    session = tmp_path / "analysis_demo"
    analysis = session / "analysis"
    analysis.mkdir(parents=True)
    report = {"episode_link_candidates": [{
        "url": "https://media.example/episode/2?from=list",
        "label": "2화", "episode_number_hint": 2, "page_url_at_event": "https://media.example/show"
    }]}
    (analysis / "separate_tab_analysis.json").write_text(json.dumps(report), encoding="utf-8")
    candidates = [{"url": "https://cdn.example/master.m3u8", "page_url": "https://media.example/episode/2?autoplay=1", "page_title": "Drama"}]
    _, episodes, mapped = attach_episode_metadata(session, candidates)
    assert len(episodes) == 1
    assert len(mapped) == 1
    assert candidates[0]["episode_number"] == 2
    path, catalog = write_episode_catalog(session, candidates, tmp_path / "catalog.json")
    assert path.exists()
    assert catalog["mapped_episode_count"] == 1
    assert catalog["episodes"][0]["media_mapping_status"] == "MAPPED"
