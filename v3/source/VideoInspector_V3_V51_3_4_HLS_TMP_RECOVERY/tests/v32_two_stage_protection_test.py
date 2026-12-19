import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import download_test


def _candidate(url, mime, kind_session=None, http=None, size=None):
    return {
        "url": url, "mime": mime, "source_site": "example.test",
        "page_title": "Test title", "video_title": "Test title",
        "analysis_session": kind_session, "http": http, "size": size,
        "page_url": "https://example.test/watch/1"
    }


def test_aes128_is_not_classified_as_drm_and_manifest_is_not_media_file(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    playlist = '#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI="key.bin"\n#EXTINF:5,\nseg.ts\n#EXT-X-ENDLIST\n'
    with patch("hls_downloader.fetch_text", return_value=playlist):
        row = download_test.diagnose_candidate_protection(
            _candidate("https://cdn.example.test/master.m3u8", "application/vnd.apple.mpegurl")
        )
    assert row["protection_discovery_status"] == "AES128_CONFIRMED"
    assert row["drm_required"] == "NOT_INDICATED_BY_HLS_KEYFORMAT"
    assert row["manifest_access_status"] == "MANIFEST_RESPONSE_RECEIVED"
    assert row["media_access_status"] == "MANIFEST_ONLY_MEDIA_SEGMENTS_UNVERIFIED"
    assert row["actual_media_data_observed"] is False
    assert row["processing_verification_status"] == "NOT_TESTED"


def test_direct_mp4_media_response_requires_status_and_nonzero_size(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    row = download_test.diagnose_candidate_protection(
        _candidate("https://cdn.example.test/movie.mp4", "video/mp4", http=200, size=4096)
    )
    assert row["protection_discovery_status"] == "UNKNOWN"
    assert row["actual_media_data_observed"] is True
    assert row["media_access_status"] == "MEDIA_RESPONSE_METADATA_CONFIRMED"
    assert row["download_assessment"] == "MEDIA_RESPONSE_OBSERVED_PROTECTION_UNKNOWN"


def test_direct_mp4_without_response_metadata_is_not_claimed_as_accessed(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    row = download_test.diagnose_candidate_protection(
        _candidate("https://cdn.example.test/movie.mp4", "video/mp4")
    )
    assert row["actual_media_data_observed"] is False
    assert row["media_access_status"] == "MEDIA_RESPONSE_UNCONFIRMED"


def test_hls_segment_response_requires_exact_url_success_and_positive_size(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    session = tmp_path / "session1"
    session.mkdir()
    (session / "events.jsonl").write_text(
        '{"type":"response","url":"https://cdn.example.test/seg.ts","status":200,"content_length":1880}\n',
        encoding="utf-8"
    )
    playlist = '#EXTM3U\n#EXTINF:5,\nhttps://cdn.example.test/seg.ts\n#EXT-X-ENDLIST\n'
    with patch("hls_downloader.fetch_text", return_value=playlist):
        row = download_test.diagnose_candidate_protection(
            _candidate("https://cdn.example.test/master.m3u8", "application/vnd.apple.mpegurl", kind_session="session1")
        )
    assert row["manifest_access_status"] == "MANIFEST_RESPONSE_RECEIVED"
    assert row["media_access_status"] == "SEGMENT_RESPONSE_METADATA_CONFIRMED"
    assert row["actual_media_data_observed"] is True


def test_session_license_signal_is_not_attributed_to_each_video(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    session = tmp_path / "session2"
    session.mkdir()
    (session / "events.jsonl").write_text(
        '{"type":"request","url":"https://license.example.test/widevine","method":"POST"}\n'
        '{"type":"response","url":"https://license.example.test/widevine","status":200}\n',
        encoding="utf-8"
    )
    row = download_test.diagnose_candidate_protection(
        _candidate("https://cdn.example.test/movie.mp4", "video/mp4", kind_session="session2")
    )
    assert row["license_request_observed"] is True
    assert row["license_response_observed"] is True
    assert row["license_signal_scope"] == "SESSION_LEVEL_OBSERVED"
    assert row["license_candidate_correlation"] == "NOT_ESTABLISHED"
    assert row["drm_classification"] == "POSSIBLE_NOT_CONFIRMED"
    assert row["final_verdict"]["downloadability"] == "NOT_ESTABLISHED_BY_PREFLIGHT"


def test_preflight_never_claims_official_download_permission(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    row = download_test.diagnose_candidate_protection(
        _candidate("https://cdn.example.test/movie.mp4", "video/mp4", http=206, size=2048)
    )
    assert row["official_download_path"] == "NOT_CHECKED"
    assert row["final_verdict"]["authorization"] == "NOT_ASSESSED_FROM_NETWORK_EVIDENCE"
    assert row["final_verdict"]["downloadability"] == "NOT_ESTABLISHED_BY_PREFLIGHT"


def test_one_candidate_exception_does_not_abort_preflight_batch(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "DOWNLOADS_ROOT", tmp_path)
    original = download_test.diagnose_candidate_protection
    calls = {"count": 0}

    def sometimes_fails(candidate):
        calls["count"] += 1
        if calls["count"] == 1:
            raise RuntimeError("synthetic malformed candidate")
        return original(candidate)

    monkeypatch.setattr(download_test, "diagnose_candidate_protection", sometimes_fails)
    json_path, text_path, rows = download_test.write_protection_preflight_report([
        {}, _candidate("https://cdn.example.test/movie.mp4", "video/mp4", http=206, size=2048)
    ])
    assert json_path.exists() and text_path.exists()
    assert len(rows) == 2
    assert "후보 1 진단 중 예외" in rows[0]["limitations"][0]
    assert rows[1]["candidate_kind"] == "DIRECT_MP4"


def test_license_signal_correlates_only_when_candidate_page_context_matches(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    session = tmp_path / "session3"
    session.mkdir()
    (session / "events.jsonl").write_text(
        '{"type":"request","url":"https://license.example.test/widevine","method":"POST","page_url_at_event":"https://example.test/watch/1","player_id":"player-1"}\n',
        encoding="utf-8"
    )
    candidate = _candidate("https://cdn.example.test/movie.mp4", "video/mp4", kind_session="session3")
    candidate["player_id"] = "player-1"
    row = download_test.diagnose_candidate_protection(candidate)
    assert row["license_candidate_correlation"] == "CORRELATED_BY_PAGE_URL+PLAYER_ID"
    assert row["drm_classification"] == "DRM_EVIDENCE_CORRELATED_NOT_CRYPTOGRAPHICALLY_VERIFIED"
    assert "LICENSE_LIKE_EVENT_CORRELATED_BY_CONTEXT_NOT_VALIDATED" in row["final_verdict"]["reason_codes"]


def test_official_download_path_requires_explicit_source_metadata(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    candidate = _candidate("https://cdn.example.test/movie.mp4", "video/mp4", http=206, size=2048)
    candidate["official_download_url"] = "https://example.test/download/123"
    candidate["download_path_type"] = "official"
    row = download_test.diagnose_candidate_protection(candidate)
    assert row["official_download_path"] == "DECLARED_BY_SOURCE_METADATA_NOT_LIVE_VERIFIED"
    assert row["final_verdict"]["authorization"] == "NOT_ASSESSED_FROM_NETWORK_EVIDENCE"


def test_malformed_jsonl_does_not_abort_protection_diagnosis(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    session = tmp_path / "session4"
    session.mkdir()
    (session / "events.jsonl").write_text('{broken json\n', encoding="utf-8")
    row = download_test.diagnose_candidate_protection(
        _candidate("https://cdn.example.test/movie.mp4", "video/mp4", kind_session="session4")
    )
    assert row["protection_discovery_status"] == "UNKNOWN"
    assert row["license_candidate_correlation"] == "NOT_ESTABLISHED"


def test_known_fairplay_keyformat_is_explicit_drm_declaration(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    playlist = '#EXTM3U\n#EXT-X-KEY:METHOD=SAMPLE-AES,URI="skd://asset",KEYFORMAT="com.apple.streamingkeydelivery"\n#EXTINF:5,\nseg.ts\n#EXT-X-ENDLIST\n'
    with patch("hls_downloader.fetch_text", return_value=playlist):
        row = download_test.diagnose_candidate_protection(
            _candidate("https://cdn.example.test/master.m3u8", "application/vnd.apple.mpegurl")
        )
    assert row["drm_systems_declared"] == ["FAIRPLAY"]
    assert row["drm_classification"] == "DRM_DECLARATION_CONFIRMED"
    assert row["actual_media_data_observed"] is False


def test_dash_known_widevine_uuid_is_explicit_declaration(tmp_path, monkeypatch):
    monkeypatch.setattr(download_test, "RESULTS_ROOT", tmp_path)
    mpd = '<MPD><Period><AdaptationSet><ContentProtection schemeIdUri="urn:uuid:edef8ba9-79d6-4ace-a3c8-27dcd51d21ed"/></AdaptationSet></Period></MPD>'
    with patch("hls_downloader.fetch_text", return_value=mpd):
        row = download_test.diagnose_candidate_protection(
            _candidate("https://cdn.example.test/manifest.mpd", "application/dash+xml")
        )
    assert row["drm_systems_declared"] == ["WIDEVINE"]
    assert row["drm_classification"] == "DRM_DECLARATION_CONFIRMED"
    assert row["media_access_status"] == "MANIFEST_ONLY_MEDIA_SEGMENTS_UNVERIFIED"
