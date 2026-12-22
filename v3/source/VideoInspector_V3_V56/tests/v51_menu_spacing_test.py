from pathlib import Path
text = (Path(__file__).resolve().parents[1] / "launcher.py").read_text(encoding="utf-8")
a = text.index('print(" 5. V3 FULL - existing CDP analyzer")')
b = text.index('print("[OTHER MODE]")', a)
assert text[a:b].rstrip().endswith("print()"), "Expected a blank line above [OTHER MODE]"
print("V53 Python menu spacing test OK")
