from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from datetime import datetime, timezone
import json
import os
import threading
import time

ROOT = Path(__file__).resolve().parents[2]
RUN_DIR = Path(os.environ.get("PIA_RUN_DIR", ROOT / "results" / "PIA" / datetime.now().strftime("PIA_%Y%m%d_%H%M%S")))
EVENTS = RUN_DIR / "RAW" / "events.jsonl"
HOST = "127.0.0.1"
PORT = 8765
LOCK = threading.Lock()
COUNTS = {}
TOTAL = 0
STARTED = datetime.now(timezone.utc)

class Handler(BaseHTTPRequestHandler):
    def _reply(self, code=200, payload=None):
        data = json.dumps(payload or {"ok": True}).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self._reply()

    def do_GET(self):
        if self.path == "/health":
            with LOCK:
                snapshot = {"ok": True, "service": "PIA", "port": PORT, "event_count": TOTAL,
                            "event_types": dict(COUNTS), "run_dir": str(RUN_DIR)}
            self._reply(200, snapshot)
        else:
            self._reply(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        global TOTAL
        if self.path != "/event":
            self._reply(404, {"ok": False, "error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 256_000:
                raise ValueError("invalid payload size")
            event = json.loads(self.rfile.read(length).decode("utf-8"))
            event["received_at_utc"] = datetime.now(timezone.utc).isoformat()
            EVENTS.parent.mkdir(parents=True, exist_ok=True)
            with LOCK:
                with EVENTS.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(event, ensure_ascii=False) + "\n")
                    f.flush()
                TOTAL += 1
                event_type = str(event.get("type") or "UNKNOWN")
                COUNTS[event_type] = COUNTS.get(event_type, 0) + 1
                current = TOTAL
            if current == 1 or current % 10 == 0:
                print(f"[PIA RECORDING] events={current} latest={event_type} file={EVENTS}", flush=True)
            self._reply(200, {"ok": True, "event_count": current})
        except Exception as exc:
            self._reply(400, {"ok": False, "error": str(exc)})

    def log_message(self, fmt, *args):
        print("[PIA HTTP] " + (fmt % args), flush=True)

def write_summary(stop_reason="CTRL_C", requested_at=None, shutdown_started=None):
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    ended = datetime.now(timezone.utc)
    summary = {
        "schema": "PIA run summary v1",
        "started_at_utc": STARTED.isoformat(),
        "ended_at_utc": ended.isoformat(),
        "event_count": TOTAL,
        "event_types": dict(COUNTS),
        "raw_events": str(EVENTS),
        "status": "STOPPED",
        "stop_reason": stop_reason,
        "stop_requested_at_utc": requested_at,
        "shutdown_started_at_utc": shutdown_started,
        "shutdown_completed_at_utc": ended.isoformat(),
        "shutdown_elapsed_seconds": round((ended - datetime.fromisoformat(shutdown_started)).total_seconds(), 3) if shutdown_started else None,
    }
    (RUN_DIR / "ANALYSIS").mkdir(exist_ok=True)
    (RUN_DIR / "SUMMARY").mkdir(exist_ok=True)
    (RUN_DIR / "ANALYSIS" / "event_analysis.json").write_text(
        json.dumps({"event_count": TOTAL, "event_types": dict(COUNTS)}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    (RUN_DIR / "SUMMARY" / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    (RUN_DIR / "session_manifest.json").write_text(json.dumps({
        "module": "PIA", "started_at_utc": STARTED.isoformat(),
        "ended_at_utc": ended.isoformat(), "status": "STOPPED",
        "stop_reason": stop_reason, "stop_requested_at_utc": requested_at,
        "shutdown_started_at_utc": shutdown_started, "shutdown_completed_at_utc": ended.isoformat(),
        "raw_events": str(EVENTS), "analysis": str(RUN_DIR / "ANALYSIS" / "event_analysis.json"),
        "summary": str(RUN_DIR / "SUMMARY" / "summary.json")
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[PIA SAVED] {RUN_DIR}", flush=True)
    if os.environ.get("PIA_HYBRID", "0") == "1":
        try:
            from hybrid_merge import build_hybrid_bundle
            merged = build_hybrid_bundle(ROOT, RUN_DIR, STARTED, ended)
            print(f"[HYBRID MERGED] PIA={merged.get('pia_event_count')} V3={merged.get('v3_event_count')} events", flush=True)
            print(f"[HYBRID FILE] {RUN_DIR / 'HYBRID' / 'combined_events.jsonl'}", flush=True)
        except Exception as exc:
            print(f"[HYBRID MERGE ERROR] {type(exc).__name__}: {exc}", flush=True)

def mark_unclosed_pia_runs():
    base = ROOT / "results" / "PIA"
    if not base.exists():
        return
    for manifest_path in base.glob("PIA_*/session_manifest.json"):
        try:
            payload = json.loads(manifest_path.read_text(encoding="utf-8"))
            if payload.get("status") == "RUNNING" and not payload.get("shutdown_completed_at_utc"):
                payload["status"] = "ABNORMAL_EXIT_DETECTED_CAUSE_UNKNOWN"
                payload["recovery_detected_at_utc"] = datetime.now(timezone.utc).isoformat()
                manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
                (manifest_path.parent / "recovery_audit.json").write_text(json.dumps({
                    "classification": "ABNORMAL_EXIT_OR_POWER_LOSS_OR_FORCED_CLOSE",
                    "cause": "UNKNOWN", "detected_at_utc": payload["recovery_detected_at_utc"],
                    "note": "정상 종료 기록이 없어 비정상 종료를 감지했으나 정확한 원인은 구분할 수 없습니다."
                }, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            continue


if __name__ == "__main__":
    try:
        import msvcrt
    except ImportError:
        msvcrt = None
    mark_unclosed_pia_runs()
    RUN_DIR.mkdir(parents=True, exist_ok=True)
    (RUN_DIR / "session_manifest.json").write_text(json.dumps({
        "module": "PIA", "started_at_utc": STARTED.isoformat(),
        "host": HOST, "port": PORT, "extension_path": str(ROOT / "03_PIA" / "browser_extension"),
        "status": "RUNNING"
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print("============================================================")
    print("PIA SAFE - Browser Observer")
    print(f"Server: http://{HOST}:{PORT}")
    print(f"Run folder: {RUN_DIR}")
    print("상태: 브라우저 이벤트 기록 중")
    print("[ENTER] 정상 종료 및 결과 저장 | [CTRL+C] 사용자 중단 및 결과 저장")
    print("종료 요청 후 진행 단계와 경과 시간을 표시합니다. CMD 창을 닫지 마세요.")
    print("============================================================", flush=True)
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    server.timeout = 0.25
    server.daemon_threads = True
    stop_reason = "UNKNOWN"
    requested_at = None
    shutdown_started = None
    last_health_print = 0.0
    try:
        while True:
            server.handle_request()
            now = time.monotonic()
            if now - last_health_print >= 5:
                with LOCK:
                    current_total = TOTAL
                print(f"[PIA 상태] 수신 이벤트={current_total} | RAW={'생성됨' if EVENTS.exists() else '아직 없음'}", flush=True)
                last_health_print = now
            if msvcrt and msvcrt.kbhit():
                key = msvcrt.getwch()
                if key in ("\r", "\n"):
                    stop_reason = "ENTER_NORMAL"
                    requested_at = datetime.now(timezone.utc).isoformat()
                    break
                if key == "\x03":
                    stop_reason = "CTRL_C_USER_INTERRUPT"
                    requested_at = datetime.now(timezone.utc).isoformat()
                    break
    except KeyboardInterrupt:
        stop_reason = "CTRL_C_USER_INTERRUPT"
        requested_at = datetime.now(timezone.utc).isoformat()
    finally:
        shutdown_started = datetime.now(timezone.utc).isoformat()
        started_mono = time.monotonic()
        print("\n[PIA 종료 요청 접수] 결과를 저장하고 있습니다. 잠시 기다려 주세요.", flush=True)
        print("[1/3] HTTP 수신 정리 중... | 예상 남은 시간: 계산 중", flush=True)
        server.server_close()
        print("[2/3] RAW / ANALYSIS / SUMMARY 저장 중...", flush=True)
        save_done = threading.Event()
        def save_heartbeat():
            began = time.monotonic()
            while not save_done.wait(5):
                elapsed = int(time.monotonic() - began)
                warning = " [저장 지연 확인 필요]" if elapsed >= 30 else ""
                print(f"[PIA 저장 진행 중] {elapsed}초 경과 | SUMMARY 생성 중{warning}", flush=True)
        heartbeat = threading.Thread(target=save_heartbeat, daemon=True)
        heartbeat.start()
        try:
            write_summary(stop_reason, requested_at, shutdown_started)
        finally:
            save_done.set()
            heartbeat.join(timeout=1)
        print("[3/3] SUMMARY 및 실행 기록 저장 완료.", flush=True)
        print(f"[PIA 종료 완료] 유형={stop_reason} | 소요={time.monotonic()-started_mono:.1f}초", flush=True)
