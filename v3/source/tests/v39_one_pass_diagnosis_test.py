from downloadability_diagnosis import _verdict

def test_validated_download_is_possible():
    assert _verdict({}, {}, {"result": {"status": "DOWNLOAD_SUCCESS"}}) == "DOWNLOAD_POSSIBLE"

def test_downloaded_but_unvalidated_is_conditional():
    assert _verdict({}, {}, {"result": {"status": "DOWNLOADED_VALIDATION_UNCONFIRMED"}}) == "CONDITIONALLY_POSSIBLE"

def test_forbidden_response_is_blocked():
    assert _verdict({}, {}, {"result": {"status": "DOWNLOAD_BLOCKED", "http": 403}}) == "BLOCKED"

def test_drm_declaration_stops_transfer():
    assert _verdict({}, {"drm_classification": "DRM_DECLARATION_CONFIRMED"}, {}) == "DRM_PROTECTED"

def test_aes128_is_not_mislabeled_as_drm_or_success():
    assert _verdict({}, {"encryption": "AES128_CONFIRMED"}, {"result": {"status": "ENCRYPTED_OR_KEYED_STREAM"}}) == "PROTECTED_OR_ENCRYPTED_REVIEW"

def test_missing_evidence_is_inconclusive():
    assert _verdict({}, {}, {}) == "INCONCLUSIVE"
