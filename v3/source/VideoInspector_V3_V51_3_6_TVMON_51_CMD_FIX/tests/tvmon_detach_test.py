from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]


def load_module():
    path = ROOT / "01_ANALYZER" / "tvmon_detach.py"
    spec = importlib.util.spec_from_file_location("tvmon_detach_test_module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_menu_uses_51_and_preserves_v3_full():
    menu = (ROOT / "VIDEO_INSPECTOR_V3.bat").read_text(encoding="utf-8")
    assert 'echo 51. TVMON ONLY - automatic player tab detach' in menu
    assert 'if "%CHOICE%"=="51" goto TVMON_DETACH' in menu
    assert 'run_tvmon_detach.bat' in menu
    assert '/D "%~dp0" "%ComSpec%" /d /k' in menu
    assert 'if "%CHOICE%"=="5" goto ANALYZER' in menu
    assert '5-1' not in menu


def test_detach_module_is_not_analysis_mode():
    source = (ROOT / "01_ANALYZER" / "tvmon_detach.py").read_text(encoding="utf-8")
    assert '"analysis_enabled": False' in source
    assert "connect_over_cdp(CDP)" in source
    assert "context.new_page()" in source
    assert "source.on(\"request\", on_request)" in source
    assert "source.on(\"framenavigated\", on_frame_navigated)" in source


def test_player_frame_candidate_ranking():
    module = load_module()
    assert module.candidate_score("https://player.example/embed/123", 640, 360, "tvmon.example") >= 5
    assert module.candidate_score("https://ads.doubleclick.net/ad", 640, 360, "tvmon.example") < 0
    assert module.candidate_score("blob:https://player.example/id", 640, 360, "tvmon.example") < 0


def test_dedicated_launcher_keeps_errors_visible():
    launcher = (ROOT / "01_ANALYZER" / "run_tvmon_detach.bat").read_text(encoding="ascii")
    assert 'cd /d "%~dp0\\.."' in launcher
    assert 'py -3.13 "01_ANALYZER\\tvmon_detach.py"' in launcher
    assert "Process finished with exit code" in launcher
    assert "pause" in launcher
