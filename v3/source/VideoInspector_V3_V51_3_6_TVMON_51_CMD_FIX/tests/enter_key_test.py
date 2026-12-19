from pathlib import Path


def main():
    source = (Path(__file__).resolve().parents[1] / "01_ANALYZER" / "main.py").read_text(encoding="utf-8")
    assert "queue.Queue(maxsize=1)" in source
    assert 'input("\\n수집 중입니다. Enter를 누르면 현재 세션을 종료합니다: ")' in source
    assert 'return stop_reason' in source
    assert 'raise KeyboardInterrupt' not in source[source.index('def wait_for_enter'):source.index('def main()')]
    print("ENTER LINE-INPUT SOURCE TEST OK")


if __name__ == "__main__":
    main()
