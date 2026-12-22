from pathlib import Path
import sys

ANALYZER = Path(__file__).resolve().parents[1] / "01_ANALYZER"
sys.path.insert(0, str(ANALYZER))
from media_status import classify_download_status


def test_no_candidate():
    assert classify_download_status({})[0] == "NO CANDIDATE"


def test_request_only_is_detecting():
    assert classify_download_status({"m": {"request_observed": True}})[0] == "DETECTING"


def test_successful_manifest_is_ready():
    state, reason = classify_download_status({"m": {"response_observed": True, "http": 200}})
    assert state == "READY"
    assert "KEY/media validation may still be pending" in reason


def test_failed_candidate_is_blocked():
    assert classify_download_status({"m": {"response_observed": True, "http": 403}})[0] == "BLOCKED"


def test_key_403_overrides_ready():
    assert classify_download_status({"m": {"response_observed": True, "http": 200}}, [403])[0] == "BLOCKED"


def test_key_200_does_not_prove_key_validity():
    assert classify_download_status({"m": {"response_observed": True, "http": 200}}, [200])[0] == "READY"
