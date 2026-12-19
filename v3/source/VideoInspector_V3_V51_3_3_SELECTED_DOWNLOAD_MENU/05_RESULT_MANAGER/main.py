from pathlib import Path
import os
import json
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    print("=" * 64)
    print("VIDEO INSPECTOR V3 - RESULT MANAGER")
    print("=" * 64)
    for group in ("ANALYZER", "DOWNLOADER", "PIA", "SUMMARY"):
        (RESULTS / group).mkdir(exist_ok=True)
    print(f"Results root: {RESULTS}")
    print("\nRecent analysis sessions:")
    sessions = sorted((p for p in RESULTS.glob("analysis_*") if p.is_dir()),
                      key=lambda p: p.stat().st_mtime, reverse=True)[:10]
    for p in sessions:
        print(f"  {p.name}")
    print("\nRecent downloader runs:")
    downloader = sorted((RESULTS / "DOWNLOADER").glob("download_*"), key=lambda p: p.stat().st_mtime, reverse=True)[:10]
    for p in downloader:
        print(f"  {p.name}")
    print("\nRecent PIA runs:")
    pia = sorted((RESULTS / "PIA").glob("PIA_*"), key=lambda p: p.stat().st_mtime, reverse=True)[:10]
    for p in pia:
        print(f"  {p.name}")
    print("\nOpening results folder...")
    try:
        os.startfile(str(RESULTS))
    except Exception as exc:
        print(f"Could not open Explorer: {exc}")
    input("\nPress Enter to return...")
if __name__ == "__main__":
    main()
