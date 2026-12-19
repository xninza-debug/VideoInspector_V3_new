import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
for folder in (ROOT / "01_ANALYZER", ROOT / "02_DOWNLOADER", ROOT / "03_PIA" / "source", ROOT / "04_SHARED" / "python"):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
