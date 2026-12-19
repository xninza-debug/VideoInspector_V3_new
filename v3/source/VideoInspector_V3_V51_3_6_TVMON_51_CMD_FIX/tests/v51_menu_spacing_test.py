from pathlib import Path
text = (Path(__file__).resolve().parents[1] / "VIDEO_INSPECTOR_V3.bat").read_text(encoding="utf-8")
needle = "echo 5. V3 FULL - existing CDP analyzer\necho.\necho [OTHER MODE]"
assert needle in text, "Expected a blank line above [OTHER MODE]"
print("V51.3.3 main menu spacing test OK")
