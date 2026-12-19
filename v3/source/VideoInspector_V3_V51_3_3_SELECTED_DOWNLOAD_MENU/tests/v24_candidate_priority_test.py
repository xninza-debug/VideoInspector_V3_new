from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import download_test as dt

linked_hls = dt.normalize_candidate({
    "url": "https://cdn.example/v.html?stream=1",
    "category": "MEDIA_MANIFEST",
    "content_type": "application/vnd.apple.mpegurl",
    "player_relation": {"confidence": "CONFIRMED"},
    "id": "linked-hls",
})
unrelated_mp4 = dt.normalize_candidate({
    "url": "https://cdn.example/trailer.mp4",
    "category": "MEDIA_FILE",
    "content_type": "video/mp4",
    "status": "STRONG_DIRECT_CANDIDATE",
    "id": "unrelated-mp4",
})
placeholder = dt.normalize_candidate({
    "url": "https://cdn.plyr.io/static/blank.mp4",
    "category": "PLAYER_PLACEHOLDER",
    "content_type": "video/mp4",
    "id": "blank",
})
assert dt.candidate_priority(linked_hls) < dt.candidate_priority(unrelated_mp4)
assert dt.candidate_kind(placeholder) == "PLAYER_ASSET"
assert dt.candidate_priority(placeholder) > dt.candidate_priority(linked_hls)

dash = dt.normalize_candidate({
    "url": "https://cdn.example/manifest?id=1",
    "category": "MEDIA_MANIFEST",
    "content_type": "application/dash+xml",
    "id": "dash",
})
assert dt.candidate_kind(dash) == "DASH_MANIFEST"
print("V24 candidate prioritization test OK")
