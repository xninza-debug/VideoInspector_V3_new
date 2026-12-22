from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_menu_51_supports_tvmon_and_av19():
    source = (ROOT / "01_ANALYZER" / "tvmon_detach.py").read_text(encoding="utf-8")
    assert '"tvmon", "av19"' in source
    assert "supported_pages" in source

def test_menu_11_rem_workaround_is_preserved_immediately_before_route():
    lines = (ROOT / "launcher.py").read_text(encoding="utf-8").splitlines()
    index = next(i for i, line in enumerate(lines) if '"11": ("Recover HLS TMP"' in line)
    assert lines[index - 1].strip() == '# rem if "%CHOICE%"=="11" goto RECOVER_HLS_TMP'

def test_existing_download_and_recovery_modules_are_preserved():
    for relative in [
        "02_DOWNLOADER/hls_downloader.py",
        "02_DOWNLOADER/dash_downloader.py",
        "02_DOWNLOADER/segment_assembler.py",
        "02_DOWNLOADER/recover_hls_tmp.py",
        "01_ANALYZER/tvmon_analyzer.py",
    ]:
        assert (ROOT / relative).is_file()
