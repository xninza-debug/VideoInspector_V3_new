import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from collectors.timeline import TimelineCollector


def main():
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "session"
        timeline = TimelineCollector(
            "storage-test",
            out,
            {
                "event_chunking": {
                    "enabled": True,
                    "max_bytes": 20 * 1024 * 1024,
                    "max_events": 0,
                }
            },
        )

        page_a = "https://example.com/watch?id=1"
        page_b = "https://example.com/watch?id=2"
        for i in range(350):
            timeline.emit("TEST_PAGE_EVENT", {"page_url": page_a, "page_id": "page-1", "n": i})
        timeline.emit("TEST_PAGE_EVENT", {"page_url": page_b, "page_id": "page-2", "n": 999})
        timeline.close()

        manifest = json.loads((out / "events_manifest.json").read_text(encoding="utf-8"))
        assert manifest["max_bytes"] == 20 * 1024 * 1024
        assert manifest["max_events"] == 0
        assert manifest["lossless_raw_events"] is True
        assert manifest["storage_close_verified"] is True

        page_map = manifest["site_page_event_chunks"]["example.com"]
        assert len(page_map) == 2
        urls = {item["page_url"] for item in page_map.values()}
        assert urls == {page_a, page_b}

        files = list((out / "sites" / "example.com").rglob("events_*.jsonl"))
        assert len(files) == 2, files
        # 350 events must not rotate at the old 300-event threshold.
        page_a_files = [p for p in files if page_a in [json.loads(x)["data"]["page_url"] for x in p.read_text(encoding="utf-8").splitlines()]]
        assert len(page_a_files) == 1, page_a_files

        root_files = list(out.glob("events_*.jsonl"))
        assert root_files, "session/system event stream must exist"

    print("TIMELINE STORAGE V18 TEST OK")


if __name__ == "__main__":
    main()
