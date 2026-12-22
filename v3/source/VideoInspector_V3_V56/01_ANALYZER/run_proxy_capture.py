from __future__ import annotations
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
mitmdump = shutil.which("mitmdump")
if not mitmdump:
    print("[ERROR] mitmproxy is not installed. Install optional requirements first.")
    input("Press Enter to return.")
    raise SystemExit(2)
print("OPTIONAL HTTPS PROXY CAPTURE")
print("This mode changes the browser proxy path and may require a locally trusted proxy CA.")
print("It is NOT required for normal V3/CDP analysis. Do not enable it on sensitive sessions.")
print("The addon stores metadata and selected text bodies, but never stores raw Cookie/Authorization header values.")
if input("Start local proxy capture on 127.0.0.1:8080? Type YES: ").strip() != "YES":
    raise SystemExit(0)
out = ROOT / "recordings" / "proxy_capture"
out.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env["V3_CAPTURE_DIR"] = str(out)
addon = Path(__file__).resolve().parent / "mitm_capture_addon.py"
print("Configure the browser proxy manually to 127.0.0.1:8080. This launcher will not change Chrome settings.")
print("Press Ctrl+C here to stop proxy capture.")
raise SystemExit(subprocess.call([mitmdump, "--listen-host", "127.0.0.1", "--listen-port", "8080", "-s", str(addon)], cwd=ROOT, env=env))
