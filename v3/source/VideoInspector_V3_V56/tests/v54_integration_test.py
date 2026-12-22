from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_v54_menu_adds_optional_tools_without_replacing_existing_entries():
    text = (ROOT / "launcher.py").read_text(encoding="utf-8")
    assert '"52": ("TVMON Detached Player Analyzer", "01_ANALYZER/tvmon_analyzer.py"' in text
    assert '"6": ("Download Manager", "02_DOWNLOADER/download_test.py"' in text
    assert '"12": ("Independent Screen / Network Recorder"' in text
    assert '"13": ("Analyze Independent Proxy Capture"' in text
    assert '"14": ("Optional Local Proxy Capture"' in text
    assert 'VIDEO INSPECTOR V3 - V55' in text


def test_tvmon_live_monitor_tracks_required_diagnostics():
    text = (ROOT / "01_ANALYZER" / "tvmon_analyzer.py").read_text(encoding="utf-8")
    for token in ("REQUEST=", "RESP=", "FAIL=", "MEDIA=", "MANIFEST=", "KEY=", "SEGMENT=",
                  "QUEUE=WAITING_FOR_SAVE", "Elapsed:", "Last event:", "KEY WARNING",
                  "wait_for_enter_with_event_pump", "page.wait_for_timeout(200)"):
        assert token in text


def test_new_code_does_not_persist_raw_proxy_credentials():
    text = (ROOT / "01_ANALYZER" / "mitm_capture_addon.py").read_text(encoding="utf-8")
    assert '"req_headers": dict(req.headers)' not in text
    assert '"res_headers": dict(res.headers)' not in text
    assert '"cookie_names": cookie_names' in text
    assert '"authorization_present": bool' in text


def test_new_code_modules_and_guidance_exist_and_no_new_code_folder_remains():
    for name in ("independent_recorder.py", "capture_analyzer.py", "mitm_capture_addon.py",
                 "run_independent_recorder.py", "run_capture_analysis.py", "run_proxy_capture.py"):
        assert (ROOT / "01_ANALYZER" / name).is_file()
    assert not (ROOT / "new_code").exists()
    assert (ROOT / "V54_TEST_GUIDE_KO.md").is_file()
