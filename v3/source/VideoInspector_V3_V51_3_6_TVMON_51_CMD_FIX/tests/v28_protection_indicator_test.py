import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("analyze_results_v28", ROOT / "01_ANALYZER" / "analyze_results.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

events = [
    {"sequence": 7, "event_type": "NETWORK_RESPONSE",
     "data": {"url": "https://theajack.github.io/disable-devtool/404.html?h=tvmon1.com",
              "title": "Not allowed"}},
    {"sequence": 8, "event_type": "NETWORK_REQUEST",
     "data": {"url": "https://example.invalid/disable-devtool/cordClip"}}
]
status = module.build_analysis_status(
    Path("."), events, [], [], [], {}, {}, {}, {}, []
)
assert status["site_protection_indicators"]["detected"] is True
assert "disable-devtool" in status["site_protection_indicators"]["markers"]
assert any(x["issue"] == "SITE_PROTECTION_INTERSTITIAL_INDICATED"
           for x in status["issues_and_errors"])
print("V28 site protection indicator test: OK")
