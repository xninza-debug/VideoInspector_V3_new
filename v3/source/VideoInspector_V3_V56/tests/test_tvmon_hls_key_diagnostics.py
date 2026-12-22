from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "01_ANALYZER" / "tvmon_analyzer.py"
spec = importlib.util.spec_from_file_location("tvmon_key_diag", P)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_manifest_key_uri_is_resolved_and_metadata_only():
    text = '#EXTM3U\n#EXT-X-KEY:METHOD=AES-128,URI="../keys/key.bin",IV=0x01\n#EXTINF:5,\nseg001.ts'
    rows = module.parse_hls_key_declarations(text, 'https://cdn.example/path/master.m3u8')
    assert len(rows) == 1
    assert rows[0]["method"] == "AES-128"
    assert rows[0]["key_uri"] == "https://cdn.example/keys/key.bin"
    assert rows[0]["iv_present"] is True
    assert "key_bytes" not in rows[0]

def test_manifest_without_key_has_no_declarations():
    assert module.parse_hls_key_declarations('#EXTM3U\n#EXTINF:5,\nseg.ts', 'https://cdn.example/a.m3u8') == []
