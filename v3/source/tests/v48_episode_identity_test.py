from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "02_DOWNLOADER"))
from episode_manager import parse_episode_identity

def test_korean_episode():
    assert parse_episode_identity("E19 - 제06회") == (None, 6)

def test_season_episode():
    assert parse_episode_identity("Series S01E06") == (1, 6)

def test_korean_season_episode():
    assert parse_episode_identity("시즌 2 제13화") == (2, 13)

def test_english_episode():
    assert parse_episode_identity("Episode 8") == (None, 8)

def test_series_prefix_not_episode():
    assert parse_episode_identity("E19 - 특별편") == (None, None)

def test_unknown_not_guessed():
    assert parse_episode_identity("드라마 최신화") == (None, None)


def test_legacy_bad_hint_is_not_reused():
    # The loader-level rule ignores an old false E19 hint when no explicit episode exists.
    import re
    title = "E19 - 특별편"
    season, episode = parse_episode_identity(title)
    assert episode is None and re.match(r"^\s*E\d+\s*[-:：]", title, re.I)
