from pathlib import Path


def test_tvmon_menu_uses_numeric_51_and_keeps_v3_full():
    root = Path(__file__).resolve().parents[1]
    menu = (root / "VIDEO_INSPECTOR_V3.bat").read_text(encoding="utf-8")
    assert 'echo 51. TVMON ONLY - automatic player tab detach' in menu
    assert 'if "%CHOICE%"=="51" goto TVMON_DETACH' in menu
    assert 'if "%CHOICE%"=="5" goto ANALYZER' in menu
    assert '5-1' not in menu


def test_old_manual_analysis_module_is_not_launched_by_menu():
    root = Path(__file__).resolve().parents[1]
    menu = (root / "VIDEO_INSPECTOR_V3.bat").read_text(encoding="utf-8")
    assert '01_ANALYZER\\tvmon_only.py' not in menu
    assert '01_ANALYZER\\tvmon_detach.py' in menu
