import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hls_downloader import parse_media_playlist


def test_aes128_declared():
    text = '''#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI="https://keys.example/key.bin",IV=0x1234\n#EXTINF:5,\nseg.ts\n#EXT-X-ENDLIST\n'''
    parsed = parse_media_playlist(text, 'https://media.example/list.m3u8')
    assert parsed['encrypted'][0]['method'] == 'AES-128'
    assert parsed['encrypted'][0]['key_uri_present'] is True
    assert parsed['encrypted'][0]['iv_present'] is True
    assert 'key_uri' not in parsed['encrypted'][0]


def test_clear_playlist():
    text = '#EXTM3U\n#EXTINF:5,\nseg.ts\n#EXT-X-ENDLIST\n'
    parsed = parse_media_playlist(text, 'https://media.example/list.m3u8')
    assert parsed['encrypted'] == []
