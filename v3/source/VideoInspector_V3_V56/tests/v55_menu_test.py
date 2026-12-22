from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_v55_menu_added_without_removing_existing_entries():
    text = (ROOT / "launcher.py").read_text(encoding="utf-8")
    assert '"55": ("Integrated Analysis + Auto Download", "01_ANALYZER/auto_download_55.py"' in text
    for token in ('"5": ("V3 FULL Analyzer"', '"51": ("TVMON / AV19 Player Detach"',
                  '"52": ("TVMON Detached Player Analyzer"', '"6": ("Download Manager"',
                  '"7": ("Result Manager"'):
        assert token in text
    assert "VIDEO INSPECTOR V3 - V55" in text


def test_menu55_uses_only_new_session_and_one_best_candidate():
    text = (ROOT / "01_ANALYZER" / "auto_download_55.py").read_text(encoding="utf-8")
    assert "before = set(" in text
    assert "p.resolve() not in before" in text
    assert "candidates.sort(key=downloader.candidate_priority)" in text
    assert "candidate = candidates[0]" in text
    assert "download_candidate(candidate, session, index=1)" in text
    assert 'key_statuses.intersection({401, 403})' in text
    assert "DRM_CONFIRMED" in text


def test_patch_pack_not_shipped_and_review_explains_decision():
    assert not (ROOT / "Patch_Pack").exists()
    review = (ROOT / "PATCH_PACK_REVIEW_KO.md").read_text(encoding="utf-8")
    assert "단순 연결" in review
    assert "DuckDB" in review


def test_version_metadata_is_v55():
    text = (ROOT / "01_ANALYZER" / "version_info.py").read_text(encoding="utf-8")
    assert "VERSION = 55" in text
    assert 'SCHEMA = "v55"' in text
