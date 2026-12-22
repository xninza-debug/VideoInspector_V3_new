from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
script = Path(__file__).resolve().parent / "independent_recorder.py"
session = input(r"Recording session folder (example: recordings\20261220_170000_123456): ").strip().strip('"')
if not session:
    print("[ERROR] A recording session folder is required.")
    input("Press Enter to return.")
    raise SystemExit(2)
args = [sys.executable, str(script), "analyze", "--session", str((ROOT / session).resolve())]
if input("Run optional Korean/English OCR analysis? (y/N): ").strip().lower() == "y":
    args.append("--ocr")
raise SystemExit(subprocess.call(args, cwd=ROOT))
