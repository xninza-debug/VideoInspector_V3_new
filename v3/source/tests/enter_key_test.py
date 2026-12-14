from pathlib import Path


def main():
    source = (Path(__file__).resolve().parents[1] / "main.py").read_text(encoding="utf-8")
    assert 'if key in ("\\r", "\\n"):' in source
    assert 'if key == "\\x03":' in source
    assert 'print("\\x1b[2J\\x1b[H", end="")' in source
    print("ENTER KEY SOURCE TEST OK")


if __name__ == "__main__":
    main()
