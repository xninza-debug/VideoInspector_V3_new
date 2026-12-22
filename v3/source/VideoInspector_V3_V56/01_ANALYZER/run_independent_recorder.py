from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import independent_recorder

if __name__ == "__main__":
    # Menu 12 starts a continuous recording by default. Ctrl+C stops and saves it.
    # Explicit CLI arguments are still accepted for advanced/manual use.
    if len(sys.argv) == 1:
        sys.argv += ["record", "--duration", "0"]
    elif sys.argv[1] not in {"record", "analyze", "-h", "--help"}:
        sys.argv[1:1] = ["record"]
    independent_recorder.main()
