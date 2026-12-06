from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from analyze_results import classify_network

category, signals, ext, mime = classify_network({
    "url": "https://cdn.plyr.io/static/blank.mp4",
    "content_type": "video/mp4",
    "resource_type": "media",
    "content_length": 1740,
    "status": 206,
})
assert category == "PLAYER_PLACEHOLDER", (category, signals)
assert "known-player-placeholder" in signals

category2, *_ = classify_network({
    "url": "https://media.example/video.mp4",
    "content_type": "video/mp4",
    "resource_type": "media",
    "content_length": 12000000,
    "status": 200,
})
assert category2 == "MEDIA_DATA", category2
print("V23 placeholder classification test OK")
