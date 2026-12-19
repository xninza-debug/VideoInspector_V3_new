from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
observer = (ROOT / "01_ANALYZER" / "collectors" / "player_observer.py").read_text(encoding="utf-8")
analyzer = (ROOT / "01_ANALYZER" / "analyze_results.py").read_text(encoding="utf-8")
readme = (ROOT / "README_V43_ORIGINAL.md").read_text(encoding="utf-8")

for token in ("thumbnail_assets", "text_tracks", "ad_ui_elements", "skip_ui_hint"):
    assert token in observer, token
for token in ("thumbnail_analysis.json", "tab_ad_flow_analysis.json", "download_diagnostics.json", "in_player_ad_analysis.json", "required_next_checks", "DIRECT_FILE_CANDIDATE_TEST_REQUIRED", "STREAM_CANDIDATE_VALIDATION_REQUIRED", "CAPTURED_WEBVTT_CUE", "sprite_coordinates"):
    assert token in analyzer, token
assert "do not automatically close" in readme.lower() or "does not automatically close" in readme.lower()
print("V22 FEATURE SOURCE TEST OK")
