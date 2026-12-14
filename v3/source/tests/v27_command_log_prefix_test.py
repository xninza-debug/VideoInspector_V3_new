from pathlib import Path
import json, sys, tempfile
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from command_log import CommandLog

with tempfile.TemporaryDirectory() as tmp:
    results = Path(tmp) / "results"
    session = results / "analysis_test"
    page = session / "sites" / "mvking19.example" / "page"
    page.mkdir(parents=True)
    (page / "events_0001.jsonl").write_text(json.dumps({"data": {"page_url_at_event": "https://mvking19.example/watch"}}) + "\n", encoding="utf-8")
    log = CommandLog(results, filename_prefix="cmd 다운로드 결과값")
    print("V27 download log")
    path = log.finalize([session])
    assert path and path.exists()
    assert path.name.startswith("cmd 다운로드 결과값 "), path.name
    assert "mvking19.example" in path.name
print("V27 download command-log prefix test OK")
