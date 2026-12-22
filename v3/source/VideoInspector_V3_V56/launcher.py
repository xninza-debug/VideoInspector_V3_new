# -*- coding: utf-8 -*-
"""VideoInspector V3 Python console launcher. Windows 10 / Python 3.13."""
from __future__ import annotations

import datetime as _dt
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs" / "launcher"
RUNNER = ROOT / "launcher_child.py"
PYTHON = sys.executable
CREATE_NEW_CONSOLE = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)

JOBS = {
    "3": ("PIA SAFE - Observer", "03_PIA/source/server.py", {"PIA_HYBRID": None}),
    "5": ("V3 FULL Analyzer", "01_ANALYZER/main.py", {}),
    "51": ("TVMON / AV19 Player Detach", "01_ANALYZER/tvmon_detach.py", {}),
    "52": ("TVMON Detached Player Analyzer", "01_ANALYZER/tvmon_analyzer.py", {}),
    "55": ("Integrated Analysis + Auto Download", "01_ANALYZER/auto_download_55.py", {}),
    "6": ("Download Manager", "02_DOWNLOADER/download_test.py", {}),
    "7": ("Result Manager", "05_RESULT_MANAGER/main.py", {}),
    "8": ("Episode Page Scan", "02_DOWNLOADER/episode_scan.py", {}),
    "9": ("Re-analyze Saved RAW Session", "01_ANALYZER/reanalyze.py", {}),
    "10": ("Site Diagnostics", "01_ANALYZER/site_diagnostics.py", {}),
    # rem if "%CHOICE%"=="11" goto RECOVER_HLS_TMP
    "11": ("Recover HLS TMP", "02_DOWNLOADER/recover_hls_tmp.py", {}),
    "12": ("Independent Screen / Network Recorder", "01_ANALYZER/run_independent_recorder.py", {}),
    "13": ("Analyze Independent Proxy Capture", "01_ANALYZER/run_capture_analysis.py", {}),
    "14": ("Optional Local Proxy Capture", "01_ANALYZER/run_proxy_capture.py", {}),
    "15": ("Analyze Independent Screen / Network Recording", "01_ANALYZER/run_independent_recorder_analysis.py", {}),
    "16": ("SmartMerge Workspace Audit / Local Assembly", "02_DOWNLOADER/smart_merge_manager.py", {}),
}

children: list[subprocess.Popen] = []
children_lock = threading.Lock()


def log_event(event: str, **data) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    row = {"time": _dt.datetime.now().astimezone().isoformat(), "event": event, **data}
    with (LOG_DIR / "launcher.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def endpoint_ok(url: str) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "VideoInspectorV3/55"})
        with urllib.request.urlopen(req, timeout=1.2) as response:
            body = response.read(4096).decode("utf-8", "replace").lower()
        return response.status == 200 and ("websocketdebuggerurl" in body or "service" in body or "status" in body)
    except Exception:
        return False


def status() -> tuple[bool, bool]:
    return endpoint_ok("http://127.0.0.1:9222/json/version"), endpoint_ok("http://127.0.0.1:8765/health")


def reap_children() -> None:
    with children_lock:
        alive = []
        for proc in children:
            code = proc.poll()
            if code is None:
                alive.append(proc)
            else:
                log_event("child_exit", pid=proc.pid, returncode=code)
        children[:] = alive


def launch(title: str, script: str, env_extra: dict | None = None) -> bool:
    target = ROOT / script
    if not target.is_file():
        print(f"[ERROR] Missing program: {script}")
        log_event("launch_missing", script=script)
        input("Press Enter to return to menu...")
        return False
    env = os.environ.copy()
    for key, value in (env_extra or {}).items():
        if value is None:
            env.pop(key, None)
        else:
            env[key] = str(value)
    cmd = [PYTHON, str(RUNNER), str(target), str(ROOT)]
    try:
        proc = subprocess.Popen(
            cmd, cwd=str(ROOT), env=env,
            creationflags=CREATE_NEW_CONSOLE,
            close_fds=True,
        )
        with children_lock:
            children.append(proc)
        log_event("child_started", title=title, script=script, pid=proc.pid)
        print(f"[OK] Started in a separate console: {title} (PID {proc.pid})")
        return True
    except Exception as exc:
        log_event("launch_error", title=title, script=script, error=repr(exc))
        print(f"[ERROR] Could not start {title}: {exc}")
        input("Press Enter to return to menu...")
        return False


def chrome_path() -> Path | None:
    candidates = [
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Google/Chrome Beta/Application/chrome.exe",
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Google/Chrome Beta/Application/chrome.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome Beta/Application/chrome.exe",
    ]
    return next((p for p in candidates if p.is_file()), None)


def launch_chrome(dedicated: bool) -> None:
    exe = chrome_path()
    if not exe:
        print("[ERROR] Chrome Beta executable was not found.")
        input("Press Enter to return to menu...")
        return
    if dedicated and endpoint_ok("http://127.0.0.1:9222/json/version"):
        print("[INFO] CDP 9222 is already responding. No second browser launched.")
        input("Press Enter to return to menu...")
        return
    args = [str(exe)]
    if dedicated:
        args += ["--remote-debugging-port=9222", f"--user-data-dir={ROOT / 'chrome_beta_profile'}",
                 "--no-first-run", "--no-default-browser-check"]
    try:
        proc = subprocess.Popen(args, cwd=str(ROOT), close_fds=True)
        log_event("chrome_started", dedicated=dedicated, pid=proc.pid, executable=str(exe))
        if dedicated:
            print("[INFO] Chrome Beta launch requested. Waiting up to 15 seconds for CDP...")
            for _ in range(15):
                if endpoint_ok("http://127.0.0.1:9222/json/version"):
                    print("[OK] CDP 9222 is responding.")
                    break
                time.sleep(1)
            else:
                print("[WARN] Chrome opened, but CDP did not respond within 15 seconds.")
        else:
            print("[OK] Regular Chrome Beta launch requested.")
    except Exception as exc:
        print(f"[ERROR] Chrome launch failed: {exc}")
        log_event("chrome_launch_error", error=repr(exc))
    input("Press Enter to return to menu...")


def launch_hybrid() -> None:
    # Keep the established order: observer first, then V3 analyzer after 2 seconds.
    launch("PIA HYBRID Observer", "03_PIA/source/server.py", {"PIA_HYBRID": "1"})
    time.sleep(2)
    launch("PIA HYBRID - V3 FULL Analyzer", "01_ANALYZER/main.py", {})


def draw_menu() -> None:
    cdp, pia = status()
    print("=" * 68)
    print("                 VIDEO INSPECTOR V3 - V55")
    print("=" * 68)
    print("[BROWSER]")
    print(" 1. Launch Chrome Beta - V3 dedicated profile / CDP")
    print(" 2. Launch regular Chrome Beta - no CDP")
    print()
    print("[ANALYSIS MODE]")
    print(" 3. PIA SAFE - browser tab/navigation observer")
    print(" 4. PIA HYBRID - PIA observer + V3 CDP analyzer")
    print(" 5. V3 FULL - existing CDP analyzer")
    print()
    print("[OTHER MODE]")
    print("51. TVMON / AV19 - automatic player tab detach")
    print("52. TVMON ANALYZER - detached player media analysis")
    print("55. Integrated analysis + automatic best-candidate download")
    print()
    print("[DOWNLOAD]")
    print(" 6. Download manager")
    print()
    print("[RESULTS]")
    print(" 7. Results manager")
    print(" 8. Episode page scan (CDP)")
    print(" 9. Re-run analysis for a saved RAW session")
    print("10. Site diagnostics")
    print("11. Recover HLS merge from existing TMP files")
    print("12. Start independent screen / OS network recording")
    print("13. Analyze local proxy capture (created by menu 14)")
    print("14. Optional local HTTP(S) proxy capture")
    print("15. Analyze independent recording (created by menu 12)")
    print()
    print("[SYSTEM]")
    print(" 0. Exit main menu")
    print("-" * 68)
    print(f"STATUS  CDP 9222: {'CONNECTED' if cdp else 'DISCONNECTED'}"
          f" | PIA 8765: {'RUNNING' if pia else 'STOPPED'}")
    reap_children()
    print(f"Managed child processes still running: {len(children)}")
    print("=" * 68)


def main() -> int:
    os.chdir(ROOT)
    log_event("launcher_start", python=sys.version, root=str(ROOT))
    while True:
        try:
            draw_menu()
            choice = input("Select: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n[INFO] Main menu interrupted. Returning to menu.")
            log_event("menu_input_interrupt")
            continue
        if choice == "0":
            log_event("launcher_exit")
            print("Main menu closed. Chrome Beta and child programs are not forcibly closed.")
            return 0
        if choice == "1":
            launch_chrome(True)
        elif choice == "2":
            launch_chrome(False)
        elif choice == "4":
            launch_hybrid()
        elif choice in JOBS:
            title, script, env = JOBS[choice]
            launch(title, script, env)
        else:
            print("[WARN] Invalid menu number.")
            time.sleep(1)


if __name__ == "__main__":
    raise SystemExit(main())
