from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parents[1]

def test_python_launcher_preserves_required_menu_routes():
    source = (ROOT / "launcher.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    jobs = next(n.value for n in ast.walk(tree)
                if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "JOBS" for t in n.targets))
    keys = {k.value for k in jobs.keys}
    assert {"3", "5", "51", "52", "6", "7", "8", "9", "10", "11"} <= keys
    assert 'elif choice == "4":' in source
    assert 'if choice == "1":' in source
    assert 'elif choice == "2":' in source

def test_menu_bat_is_only_python_bootstrap():
    source = (ROOT / "VIDEO_INSPECTOR_V3.bat").read_text(encoding="ascii").lower()
    assert 'py -3.13 "launcher.py"' in source
    assert "goto " not in source
    assert "set /p" not in source

def test_child_runner_records_exceptions_and_exit():
    source = (ROOT / "launcher_child.py").read_text(encoding="utf-8")
    assert "traceback.print_exc()" in source
    assert "child_" in source
    assert "Press Enter to close this program window" in source
    assert "sys.path.insert(0, str(target.parent))" in source

def test_menu_11_is_mapped_to_hls_tmp_recovery():
    source = (ROOT / "launcher.py").read_text(encoding="utf-8")
    assert '"11": ("Recover HLS TMP", "02_DOWNLOADER/recover_hls_tmp.py"' in source
