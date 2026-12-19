from pathlib import Path
import json, sys, tempfile
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import download_test as dt

with tempfile.TemporaryDirectory() as tmp:
    results = Path(tmp) / "results"
    s1 = results / "analysis_20261204_145115_a"
    s2 = results / "analysis_20261204_145259_b"
    for session, title, url in [
        (s1, "AV19T 영상 1", "https://media.example/one.m3u8?sig=1"),
        (s2, "AV19T 영상 2", "https://media.example/two.m3u8?sig=2"),
    ]:
        analysis = session / "analysis"
        analysis.mkdir(parents=True)
        payload = {"candidates": [{
            "url": url,
            "category": "MEDIA_MANIFEST",
            "mime": "application/vnd.apple.mpegurl",
            "page_url_at_event": "https://av19t.example/watch",
            "page_title_at_event": title,
            "player_relation": {"player_id": "p1", "confidence": "CONFIRMED"},
        }]}
        (analysis / "media_analysis.json").write_text(json.dumps(payload), encoding="utf-8")
    original = dt.RESULTS_ROOT
    dt.RESULTS_ROOT = results
    try:
        sessions, usable, skipped, candidates = dt._load_all_session_candidates()
        assert len(sessions) == 2, sessions
        assert len(usable) == 2, usable
        assert not skipped, skipped
        assert len(candidates) == 2, candidates
        assert {c["analysis_session"] for c in candidates} == {s1.name, s2.name}
        assert all(c["session_refs"] == [c["analysis_session"]] for c in candidates)
        out, _ = dt.output_folder_for(candidates[0], s1, 1)
        assert candidates[0]["analysis_session"] in str(out), out
    finally:
        dt.RESULTS_ROOT = original
print("V27 multi-session collection and session-specific output test OK")
