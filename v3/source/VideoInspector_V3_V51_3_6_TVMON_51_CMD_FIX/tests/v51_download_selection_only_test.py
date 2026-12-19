from pathlib import Path
import builtins, sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_DOWNLOADER"))
import download_test as dt

candidates = [
    {"url": "https://cdn.example/one.mp4", "mime": "video/mp4", "id": "1", "title": "One"},
    {"url": "https://cdn.example/two.m3u8", "mime": "application/vnd.apple.mpegurl", "id": "2", "title": "Two"},
    {"url": "https://cdn.example/three.mp4", "mime": "video/mp4", "id": "3", "title": "Three"},
]
answers = iter(["5", "1,3"])
old_input = builtins.input
try:
    builtins.input = lambda prompt="": next(answers)
    selected, eligible = dt.choose_action(candidates)
finally:
    builtins.input = old_input
assert [x["id"] for x in selected] == ["1", "3"], selected
assert len(eligible) == 3

answers = iter(["5", "2-3"])
try:
    builtins.input = lambda prompt="": next(answers)
    selected, eligible = dt.choose_action(candidates)
finally:
    builtins.input = old_input
assert [x["id"] for x in selected] == ["2", "3"], selected
print("V51.3.3 selected-number download test OK")
