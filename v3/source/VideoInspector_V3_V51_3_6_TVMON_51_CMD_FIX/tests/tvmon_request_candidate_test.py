from tvmon_analyzer import make_candidate, classify_media


def test_tvmon_can_record_manifest_request_before_response():
    candidate = make_candidate(
        "https://media.example.test/master.m3u8?token=abc", "", None, None, {},
        "https://tvmon.example.test/watch/1", "Test title", "tvmon.example.test",
        "https://player.example.test/embed/1",
    )
    assert candidate is not None
    assert candidate["category"] == "MEDIA_MANIFEST"
    assert candidate["http"] is None
    assert candidate["downloadability"] == "REQUEST_OBSERVED_NO_RESPONSE"


def test_tvmon_response_enrichment_classification_supports_mime_without_suffix():
    assert classify_media("https://media.example.test/playlist?id=1", "application/vnd.apple.mpegurl") == "MEDIA_MANIFEST"


def test_tvmon_does_not_promote_individual_segments_to_full_video():
    assert classify_media("https://media.example.test/segment_001.ts", "video/mp2t") is None
