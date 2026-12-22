# -*- coding: utf-8 -*-
"""Child console wrapper: preserves live output and records exit/error details."""
from __future__ import annotations
import datetime
import json
import runpy
import sys
import traceback
from pathlib import Path

class Tee:
    def __init__(self, stream, log):
        self.stream, self.log = stream, log
    def write(self, value):
        self.stream.write(value); self.stream.flush()
        self.log.write(value); self.log.flush()
        return len(value)
    def flush(self):
        self.stream.flush(); self.log.flush()
    def isatty(self):
        return getattr(self.stream, "isatty", lambda: False)()

def main():
    if len(sys.argv) < 3:
        print("[ERROR] Child runner requires target script and project root.")
        return 2
    target, root = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    log_dir = root / "logs" / "launcher"
    log_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    log_path = log_dir / f"child_{target.stem}_{stamp}.log"
    code = 0
    with log_path.open("w", encoding="utf-8", errors="replace") as log:
        old_out, old_err = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = Tee(old_out, log), Tee(old_err, log)
        try:
            import os
            os.chdir(target.parent if target.name == "recover_hls_tmp.py" else root)
            sys.path.insert(0, str(target.parent))
            sys.path.insert(0, str(root))
            sys.argv = [str(target)]
            runpy.run_path(str(target), run_name="__main__")
        except SystemExit as exc:
            code = exc.code if isinstance(exc.code, int) else (0 if exc.code is None else 1)
        except KeyboardInterrupt:
            code = 130
            print("\n[INFO] Interrupted by user (Ctrl+C).")
        except BaseException:
            code = 1
            traceback.print_exc()
        finally:
            sys.stdout, sys.stderr = old_out, old_err
    print(f"\n[CHILD EXIT] Return code: {code}")
    print(f"[CHILD LOG] {log_path}")
    try:
        input("Press Enter to close this program window...")
    except EOFError:
        pass
    return code

if __name__ == "__main__":
    raise SystemExit(main())
