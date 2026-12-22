import io
import pytest
import hls_downloader as hls


class FakeResponse:
    def __init__(self, body, content_type='application/octet-stream'):
        self.body = body
        self.headers = {'Content-Type': content_type}
    def __enter__(self): return self
    def __exit__(self, *_args): return False
    def getcode(self): return 200
    def read(self, _n=-1): return self.body


def test_hls_key_response_rejects_65_byte_html_without_persisting_body(monkeypatch):
    body = b'<html>' + b'x' * 59
    assert len(body) == 65
    monkeypatch.setattr(hls, '_request', lambda *_a, **_k: FakeResponse(body, 'text/html'))
    with pytest.raises(hls.KeyResponseError) as caught:
        hls._fetch_aes128_key('https://media.example/key')
    assert caught.value.diagnostics['received_bytes'] == 65
    assert caught.value.diagnostics['body_kind'] == 'TEXT_OR_ERROR_DOCUMENT'
    assert caught.value.diagnostics['body_saved'] is False


def test_hls_key_response_accepts_exactly_16_raw_bytes(monkeypatch):
    body = bytes(range(16))
    monkeypatch.setattr(hls, '_request', lambda *_a, **_k: FakeResponse(body))
    assert hls._fetch_aes128_key('https://media.example/key') == body
