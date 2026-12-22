from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
script = Path(__file__).resolve().parent / "capture_analyzer.py"
session = input("Capture session folder [recordings/proxy_capture]: ").strip() or "recordings/proxy_capture"
cmd = [sys.executable, str(script), "--session", str((ROOT / session).resolve())]
raise SystemExit(subprocess.call(cmd, cwd=ROOT))
