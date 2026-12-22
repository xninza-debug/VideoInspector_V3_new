import json
import tempfile
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from issue_tracker import build_issue_index


def run():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        page = root / "sites" / "example.com" / "page"
        page.mkdir(parents=True)
        raw = page / "events_0001.jsonl"
        raw.write_text(
            json.dumps({"sequence": 1, "event_type": "NETWORK_RESPONSE",
                        "data": {"status": 403, "url": "https://cdn.example/video.mp4"}}) + "\n"
            + json.dumps({"sequence": 2, "event_type": "PLAYER_FRAME_UNAVAILABLE",
                          "data": {"reason": "Frame was detached"}}) + "\n",
            encoding="utf-8")
        first = build_issue_index(root, [], [raw])
        assert first["summary"]["issue_count"] == 2
        assert first["summary"]["issue_files_rescanned"] == 1
        second = build_issue_index(root, [], [raw])
        assert second["summary"]["issue_count"] == 2
        assert second["summary"]["issue_files_rescanned"] == 0
        assert second["summary"]["issue_files_reused"] == 1
        raw.write_text(raw.read_text(encoding="utf-8") +
                       json.dumps({"sequence": 3, "event_type": "NETWORK_REQUEST_FAILED",
                                   "data": {"url": "https://cdn.example/a.ts", "error": "timeout"}}) + "\n",
                       encoding="utf-8")
        third = build_issue_index(root, [], [raw])
        assert third["summary"]["issue_count"] == 3
        assert third["summary"]["issue_files_rescanned"] == 1
    print("V29 issue tracker incremental test: OK")


if __name__ == "__main__":
    run()
