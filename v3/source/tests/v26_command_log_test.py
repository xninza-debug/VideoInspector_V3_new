from pathlib import Path
import json, sys, tempfile
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from command_log import CommandLog

with tempfile.TemporaryDirectory() as tmp:
    results = Path(tmp) / "results"
    session = results / "analysis_test"
    page = session / "sites" / "av19t.example" / "page"
    page.mkdir(parents=True)
    (page / "events_0001.jsonl").write_text(json.dumps({"event_type":"PAGE_LOAD", "data":{"page_url":"https://av19t.example/watch"}})+"\n", encoding="utf-8")
    log = CommandLog(results)
    print("V26 command log test output")
    path = log.finalize(session)
    assert path and path.exists(), path
    assert path.name.startswith("cmd 분석 결과값 ") and "av19t.example" in path.name, path.name
    assert "V26 command log test output" in path.read_text(encoding="utf-8")
print("V26 automatic command log test OK")
