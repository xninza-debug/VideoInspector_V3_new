import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "02_DOWNLOADER"))
from episode_manager import attach_episode_metadata, write_episode_catalog

def test_episode_page_media_exact_match_and_title_mapping(tmp_path):
    (tmp_path / "analysis").mkdir()
    (tmp_path / "analysis" / "separate_tab_analysis.json").write_text(json.dumps({
        "episode_link_candidates": [
            {"url":"https://mimitv.example/drama/ep16", "label":"두번째 시그널 제16회"},
            {"url":"https://mimitv.example/drama/ep17", "label":"두번째 시그널 제17회"}
        ]
    }), encoding="utf-8")
    candidates=[{"url":"https://cdn.example/e16/master.m3u8", "page_url":"https://mimitv.example/drama/ep16", "request_context":{"referer":"https://mimitv.example/drama/ep16"}, "category":"MEDIA_MANIFEST"}]
    _, episodes, mapped=attach_episode_metadata(tmp_path,candidates)
    assert len(episodes)==2 and len(mapped)==1
    assert mapped[0]["episode_number"]==16
    assert mapped[0]["episode_title"]=="두번째 시그널 제16회"
    assert mapped[0]["episode_mapping_status"]=="EXACT_PAGE_OR_REFERER_MATCH"

def test_ambiguous_episode_match_is_not_guessed(tmp_path):
    (tmp_path / "analysis").mkdir()
    (tmp_path / "analysis" / "separate_tab_analysis.json").write_text(json.dumps({
        "episode_link_candidates":[{"url":"https://site.test/ep1","label":"1회"},{"url":"https://site.test/ep2","label":"2회"}]
    }),encoding="utf-8")
    rows=[{"url":"https://cdn.test/master.m3u8","page_url":"https://site.test/ep1","request_context":{"referer":"https://site.test/ep2"}}]
    _,_,mapped=attach_episode_metadata(tmp_path,rows)
    assert mapped==[]

def test_catalog_marks_each_episode_download_readiness(tmp_path):
    (tmp_path / "analysis").mkdir()
    (tmp_path / "analysis" / "separate_tab_analysis.json").write_text(json.dumps({
        "episode_link_candidates":[{"url":"https://site.test/ep1","label":"제1회"},{"url":"https://site.test/ep2","label":"제2회"}]
    }),encoding="utf-8")
    candidates=[{"url":"https://cdn.test/e1.m3u8","page_url":"https://site.test/ep1","category":"MEDIA_MANIFEST"}]
    _,catalog=write_episode_catalog(tmp_path,candidates,tmp_path/"catalog.json")
    assert catalog["mapped_episode_count"]==1
    assert catalog["episodes"][0]["download_ready"] is True
    assert catalog["episodes"][1]["download_ready"] is False
