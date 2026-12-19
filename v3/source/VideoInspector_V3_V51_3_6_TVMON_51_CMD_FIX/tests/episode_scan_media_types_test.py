from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "02_DOWNLOADER"))
from episode_scan import is_media


def test_episode_scan_detects_hls_dash_and_direct_files():
    assert is_media("https://cdn.example.test/master.m3u8?token=x")
    assert is_media("https://cdn.example.test/manifest.mpd")
    assert is_media("https://cdn.example.test/movie.mp4")


def test_episode_scan_detects_transport_stream_and_dash_segments():
    assert is_media("https://cdn.example.test/segment.ts?token=x")
    assert is_media("https://cdn.example.test/chunk.m4s")
    assert is_media("https://cdn.example.test/init.cmfv")
    assert is_media("https://cdn.example.test/audio.cmfa")
    assert is_media("https://cdn.example.test/segment", "video/mp2t")


def test_episode_scan_ignores_unrelated_assets():
    assert not is_media("https://cdn.example.test/player.js", "application/javascript")
    assert not is_media("https://cdn.example.test/poster.jpg", "image/jpeg")
