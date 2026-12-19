from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
source = (ROOT / "01_ANALYZER" / "main.py").read_text(encoding="utf-8")
close_pos = source.index("manager.close()")
drain_pos = source.index("drained_before_transport_stop = manager.wait_for_callbacks", close_pos)
stop_pos = source.index("playwright.stop()", drain_pos)
assert close_pos < drain_pos < stop_pos
assert "timeout_seconds=15.0" in source[drain_pos:stop_pos]
print("V25 shutdown order test OK: detach -> drain callbacks -> stop Playwright")
