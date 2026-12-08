# -*- coding: utf-8 -*-
"""Run a TVMON script with live console output and a UTF-8 transcript."""
import runpy
import sys
import traceback
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
RESULTS = BASE / "tvmon_test_results"

class Tee:
    def __init__(self, *streams):
        self.streams = streams
    def write(self, value):
        for stream in self.streams:
            try:
                stream.write(value)
                stream.flush()
            except Exception:
                pass
        return len(value)
    def flush(self):
        for stream in self.streams:
            try:
                stream.flush()
            except Exception:
                pass
    def isatty(self):
        return any(getattr(stream, "isatty", lambda: False)() for stream in self.streams)

def main():
    if len(sys.argv) < 2:
        print("[ERROR] No target script was specified.")
        return 2
    target = Path(sys.argv[1]).resolve()
    if not target.is_file() or target.suffix.lower() != ".py":
        print("[ERROR] Target Python script was not found:", target)
        return 2
    RESULTS.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_path = RESULTS / f"launcher_{target.stem}_{run_id}.txt"
    original_out, original_err = sys.stdout, sys.stderr
    exit_code = 0
    with log_path.open("w", encoding="utf-8", buffering=1) as log:
        sys.stdout = Tee(original_out, log)
        sys.stderr = Tee(original_err, log)
        print("[START]", datetime.now().isoformat(timespec="seconds"))
        print("[TARGET]", target.name)
        print("[LOG]", log_path)
        try:
            sys.argv = [str(target)]
            runpy.run_path(str(target), run_name="__main__")
        except SystemExit as exc:
            code = exc.code
            exit_code = code if isinstance(code, int) else (0 if code is None else 1)
        except BaseException:
            traceback.print_exc()
            exit_code = 1
        finally:
            print("[EXIT_CODE]", exit_code)
            print("[END]", datetime.now().isoformat(timespec="seconds"))
            sys.stdout.flush()
            sys.stderr.flush()
            sys.stdout, sys.stderr = original_out, original_err
    print("[TRANSCRIPT_SAVED]", log_path)
    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
