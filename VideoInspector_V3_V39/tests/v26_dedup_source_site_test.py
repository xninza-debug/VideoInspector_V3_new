from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import download_test as dt

media = "https://k.vdnext.example/path/master.m3u8?token=abc"
data = {"items": [
    {"url": media, "category": "MEDIA_MANIFEST", "mime": "application/vnd.apple.mpegurl",
     "page_url_at_event": "https://av19t.example/watch/12", "page_title_at_event": "AV19T 영상 제목",
     "player_relation": {"player_id": "p1", "confidence": "CONFIRMED"}},
    {"url": media + "#player", "category": "MEDIA_MANIFEST", "mime": "application/vnd.apple.mpegurl",
     "page_url": "https://av19t.example/watch/12", "page_title": "AV19T 영상 제목",
     "source_site": "k.vdnext.example", "player_id": "p1"},
]}
candidates = dt.collect_candidates(data)
assert len(candidates) == 1, candidates
item = candidates[0]
assert dt.candidate_site_label(item) == "av19t.example"
assert dt.candidate_title(item) == "AV19T 영상 제목"
assert len(item.get("source_page_urls", [])) == 1
assert dt.candidate_kind(item) == "HLS_MANIFEST"
print("V26 URL deduplication and source-site attribution test OK")
