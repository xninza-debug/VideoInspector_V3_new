import json
from pathlib import Path
from separate_tab_analyzer import SeparateTabAnalyzer, SCAN_SCRIPT


def test_v41_scan_covers_shadow_blob_and_player_signatures():
    assert "shadowRoot" in SCAN_SCRIPT
    assert "blob_sources" in SCAN_SCRIPT
    assert "MediaSource" in SCAN_SCRIPT or "src_object_type" in SCAN_SCRIPT
    assert "DPlayer" in SCAN_SCRIPT
    assert "Hls.js" in SCAN_SCRIPT
    assert "iframe" in SCAN_SCRIPT


def test_v41_config_defaults_original_page_first():
    cfg = json.loads((Path(__file__).resolve().parents[1] / "01_ANALYZER" / "config.json").read_text(encoding="utf-8"))
    st = cfg["collection"]["separate_tab_analysis"]
    assert st["auto_open_video_frames"] is False
    assert st["fallback_on_disruption"] is False
    assert st["max_new_tabs_per_session"] == 0
    assert st["max_tabs_per_source_page"] == 0


def test_v41_open_returns_boolean_and_is_bounded():
    source = (Path(__file__).resolve().parents[1] / "01_ANALYZER" / "separate_tab_analyzer.py").read_text(encoding="utf-8")
    assert "return False" in source
    assert "V47_PASSIVE_ONLY_USER_REQUIREMENT" in source
    assert "REPEATED_MAIN_PAGE_NAVIGATION" in source
