from pathlib import Path
import builtins, sys, tempfile
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import download_test as dt

source = {"items": [
    {"url": "https://media.example/a.m3u8", "category": "MEDIA_MANIFEST",
     "content_type": "application/vnd.apple.mpegurl",
     "page_title_at_event": "테스트 영상 A",
     "page_url_at_event": "https://av19t.example/watch/1",
     "player_relation": {"player_id": "p1", "confidence": "CONFIRMED"}},
    {"url": "https://media.example/b.mp4", "category": "MEDIA_FILE",
     "content_type": "video/mp4", "page_title": "테스트 영상 B",
     "page_url": "https://mvking.example/video/2"},
    {"url": "https://media.example/seg.ts", "category": "MEDIA_SEGMENT",
     "content_type": "video/mp2t", "page_title": "세그먼트",
     "page_url": "https://mvking.example/video/2"},
]}
candidates = dt.collect_candidates(source)
assert len(candidates) == 3, candidates
a = next(x for x in candidates if x["url"].endswith("a.m3u8"))
assert dt.candidate_title(a) == "테스트 영상 A"
assert dt.candidate_site_label(a) == "av19t.example"
assert a["page_url"].endswith("/watch/1")
assert dt.candidate_kind(a) == "HLS_MANIFEST"

old_input = builtins.input
try:
    builtins.input = lambda prompt="": "2"
    selected, eligible = dt.choose_action(candidates)
    assert len(selected) == 2, selected
    assert all(dt.candidate_kind(x) in {"DIRECT_MP4", "HLS_MANIFEST", "OTHER_VIDEO"} for x in selected)
finally:
    builtins.input = old_input

with tempfile.TemporaryDirectory() as tmp:
    dt.DOWNLOADS_ROOT = Path(tmp)
    folder, title = dt.output_folder_for(a, Path("analysis_test"), 1)
    assert title == "테스트 영상 A"
    assert "av19t.example" in str(folder) and "테스트 영상 A" in str(folder)
print("V25 site/title metadata, batch selection and output naming test OK")
