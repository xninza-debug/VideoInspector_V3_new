from pathlib import Path
import importlib.util

MAIN = Path(__file__).resolve().parents[1] / "01_ANALYZER" / "main.py"
spec = importlib.util.spec_from_file_location("v3_main_status", MAIN)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_no_candidate_state():
    state, *_ = module._live_media_status({"event_type_counts": {}})
    assert state == "NO CANDIDATE"

def test_manifest_request_waits_for_response():
    state, *_ = module._live_media_status({"event_type_counts": {"MANIFEST_REQUEST_CANDIDATE": 1}})
    assert state == "DETECTING"

def test_manifest_success_is_ready_not_completed():
    state, reason, *_ = module._live_media_status({"event_type_counts": {"MANIFEST_REQUEST_CANDIDATE": 1, "MANIFEST_RESPONSE_HTTP_2XX": 1}})
    assert state == "READY"
    assert "not yet verified" in reason

def test_key_forbidden_blocks_even_when_manifest_succeeded():
    state, reason, *_ = module._live_media_status({"event_type_counts": {"MANIFEST_RESPONSE_HTTP_2XX": 1, "KEY_RESPONSE_HTTP_403": 1}})
    assert state == "BLOCKED"
    assert "401/403" in reason
