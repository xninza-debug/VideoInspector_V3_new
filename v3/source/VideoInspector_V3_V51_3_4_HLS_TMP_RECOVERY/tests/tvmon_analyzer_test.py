from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]


def load_module():
    path = ROOT / "01_ANALYZER" / "tvmon_analyzer.py"
    spec = importlib.util.spec_from_file_location("tvmon_analyzer_test_module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_menu_adds_52_without_changing_existing_modes():
    menu = (ROOT / "VIDEO_INSPECTOR_V3.bat").read_text(encoding="utf-8")
    assert 'echo 51. TVMON ONLY - automatic player tab detach' in menu
    assert 'echo 52. TVMON ANALYZER - detached player media analysis' in menu
    assert 'if "%CHOICE%"=="51" goto TVMON_DETACH' in menu
    assert 'if "%CHOICE%"=="52" goto TVMON_ANALYZER' in menu
    assert 'py -3.13 "01_ANALYZER\\tvmon_analyzer.py"' in menu
    assert 'if "%CHOICE%"=="5" goto ANALYZER' in menu
    assert 'if "%CHOICE%"=="6" goto DOWNLOADER' in menu


def test_media_classification_keeps_only_whole_asset_candidates():
    module = load_module()
    assert module.classify_media("https://cdn.example/master.m3u8?sig=x", "") == "MEDIA_MANIFEST"
    assert module.classify_media("https://cdn.example/manifest.mpd", "application/dash+xml") == "MEDIA_MANIFEST"
    assert module.classify_media("https://cdn.example/video.mp4", "video/mp4") == "MEDIA_FILE"
    assert module.classify_media("https://cdn.example/seg-001.ts", "video/mp2t") is None
    assert module.classify_media("https://cdn.example/seg-001.m4s", "video/iso.segment") is None


def test_candidate_schema_is_compatible_with_download_manager():
    module = load_module()
    candidate = module.make_candidate(
        "https://cdn.example/movie.m3u8?token=abc", "application/vnd.apple.mpegurl",
        200, "512", {"referer": "https://tvmon.example/watch", "cookie": "sid=secret"},
        "https://tvmon.example/watch", "Sample title", "tvmon.example",
        "https://bunny-video.com/v/player123",
    )
    assert candidate["category"] == "MEDIA_MANIFEST"
    assert candidate["http"] == 200
    assert candidate["player_id"] == "player123"
    assert candidate["request_context"]["cookie_present"] is True
    assert candidate["request_context"]["cookie_names"] == ["sid"]
    assert "secret" not in str(candidate)


def test_tvmon_analysis_folder_is_discovered_by_option_6_loader(tmp_path, monkeypatch):
    import json
    import sys
    shared = ROOT / "04_SHARED" / "python"
    analyzer = ROOT / "01_ANALYZER"
    for item in (shared, analyzer):
        if str(item) not in sys.path:
            sys.path.insert(0, str(item))
    path = ROOT / "02_DOWNLOADER" / "download_test.py"
    spec = importlib.util.spec_from_file_location("tvmon_downloader_integration_test", path)
    downloader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(downloader)
    monkeypatch.setattr(downloader, "RESULTS_ROOT", tmp_path)
    session = tmp_path / "analysis_tvmon_fixture"
    analysis_dir = session / "analysis"
    analysis_dir.mkdir(parents=True)
    payload = {
        "candidates": [{
            "id": "TVMON_FIXTURE", "url": "https://cdn.example/movie.m3u8?sig=ok",
            "category": "MEDIA_MANIFEST", "mime": "application/vnd.apple.mpegurl",
            "http": 200, "status": 200, "page_url": "https://tvmon.example/watch",
            "page_title": "Fixture movie", "source_site": "tvmon.example",
        }]
    }
    (analysis_dir / "media_analysis.json").write_text(json.dumps(payload), encoding="utf-8")
    sessions = downloader.all_session_dirs()
    assert [x.name for x in sessions] == ["analysis_tvmon_fixture"]
    _, loaded = downloader.load_analysis(sessions[0])
    candidates = downloader.collect_candidates(loaded)
    assert len(candidates) == 1
    assert candidates[0]["url"].startswith("https://cdn.example/movie.m3u8")
    assert candidates[0]["page_url"] == "https://tvmon.example/watch"


def test_latest_51_detach_record_selects_matching_player_tab(tmp_path):
    import json
    module = load_module()

    class FakePage:
        def __init__(self, url):
            self.url = url
        def is_closed(self):
            return False

    folder = tmp_path / "tvmon_detach_fixture"
    folder.mkdir()
    (folder / "detach_status.json").write_text(json.dumps({
        "new_tab_url": "https://bunny-video.com/v/player-fixture"
    }), encoding="utf-8")
    pages = [FakePage("https://tvmon.example/watch"), FakePage("https://bunny-video.com/v/player-fixture")]
    selected = module.resolve_latest_detached_tab(pages, tmp_path)
    assert selected is pages[1]
