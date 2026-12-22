from pathlib import Path
from episode_manager import load_episode_rows, attach_episode_metadata
import json


def test_episode_manager_reads_data_url_fields_and_maps_direct_page_evidence(tmp_path):
    session = tmp_path / "analysis_demo"
    (session / "analysis").mkdir(parents=True)
    report = session / "analysis" / "separate_tab_analysis.json"
    report.write_text(json.dumps({"episode_link_candidates": [
        {"data_url": "https://mimitv.example/series/episode-02", "label": "제2화"}
    ]}, ensure_ascii=False), encoding="utf-8")
    _, episodes = load_episode_rows(session)
    assert len(episodes) == 1
    assert episodes[0]["episode_number"] == 2
    candidate = {"url": "https://cdn.example/master.m3u8", "page_url": "https://mimitv.example/series/episode-02"}
    _, _, mapped = attach_episode_metadata(session, [candidate])
    assert len(mapped) == 1
    assert mapped[0]["episode_number"] == 2
    assert mapped[0]["episode_mapping_status"] == "EXACT_PAGE_OR_REFERER_MATCH"


def test_episode_dom_scanner_includes_buttons_and_data_url_controls():
    source = Path(__file__).resolve().parents[1] / "01_ANALYZER" / "separate_tab_analyzer.py"
    text = source.read_text(encoding="utf-8")
    assert "button,[role=button]" in text
    assert "data-href" in text and "data-url" in text
    assert "VISIBLE_LINK_OR_EPISODE_CONTROL" in text
