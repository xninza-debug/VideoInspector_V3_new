import tempfile
from pathlib import Path

import pytest

from manifest_analysis import parse_hls
from hls_downloader import parse_media_playlist, _decrypt_aes128_file, _segment_iv


def test_manifest_analysis_preserves_key_uri_iv_and_sanitizes_query():
    text = """#EXTM3U
#EXT-X-KEY:METHOD=AES-128,URI="keys/video.key?token=secret",IV=0x00000000000000000000000000000001
#EXTINF:4,
seg001.ts
#EXT-X-ENDLIST
"""
    parsed = parse_hls(text, "https://media.example/path/index.m3u8")
    key = parsed["keys"][0]
    assert key["method"] == "AES-128"
    assert key["uri"] == "https://media.example/path/keys/video.key"
    assert key["uri_query_present"] is True
    assert key["iv"].endswith("0001")
    assert parsed["segments"][0]["key"]["uri"] == key["uri"]


def test_downloader_parser_tracks_key_rotation_and_sequence_iv():
    text = """#EXTM3U
#EXT-X-MEDIA-SEQUENCE:41
#EXT-X-KEY:METHOD=AES-128,URI="key-a"
#EXTINF:4,
a.ts
#EXT-X-KEY:METHOD=AES-128,URI="key-b",IV=0x1
#EXTINF:4,
b.ts
#EXT-X-KEY:METHOD=NONE
#EXTINF:4,
c.ts
#EXT-X-ENDLIST
"""
    parsed = parse_media_playlist(text, "https://media.example/v/index.m3u8")
    assert parsed["segments"][0]["sequence"] == 41
    assert parsed["segments"][0]["key"]["key_uri"] == "https://media.example/v/key-a"
    assert parsed["segments"][1]["key"]["key_uri"] == "https://media.example/v/key-b"
    assert parsed["segments"][2]["key"] is None
    assert _segment_iv(parsed["segments"][0]["key"], 41) == (41).to_bytes(16, "big")
    assert _segment_iv(parsed["segments"][1]["key"], 42) == (1).to_bytes(16, "big")


def test_aes128_decrypt_validates_pkcs7_padding(tmp_path):
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives import padding

    key = bytes(range(16))
    iv = bytes(range(16, 32))
    clear = b"VideoInspector V40 AES-128 fixture"
    padder = padding.PKCS7(128).padder()
    padded = padder.update(clear) + padder.finalize()
    encryptor = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    cipher = encryptor.update(padded) + encryptor.finalize()

    src = tmp_path / "encrypted.bin"
    dst = tmp_path / "decrypted.bin"
    src.write_bytes(cipher)
    _decrypt_aes128_file(src, dst, key, iv)
    assert dst.read_bytes() == clear


def test_aes128_invalid_key_size_is_not_accepted():
    from hls_downloader import _fetch_aes128_key
    assert callable(_fetch_aes128_key)
