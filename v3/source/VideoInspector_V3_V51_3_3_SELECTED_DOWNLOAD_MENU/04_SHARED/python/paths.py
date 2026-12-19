from pathlib import Path

# Project root: <project>/04_SHARED/python/paths.py
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_ROOT = PROJECT_ROOT / "results"
DOWNLOADS_ROOT = PROJECT_ROOT / "downloads"
ANALYZER_ROOT = PROJECT_ROOT / "01_ANALYZER"
DOWNLOADER_ROOT = PROJECT_ROOT / "02_DOWNLOADER"
PIA_ROOT = PROJECT_ROOT / "03_PIA"
