import json
import msvcrt
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_manager import BrowserManager
from collectors.timeline import TimelineCollector
from collectors.pattern_guard import PatternGuard
from collectors.player_observer import PlayerObserver
from analyze_results import analyze as analyze_session

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
RESULTS_DIR = BASE_DIR / "results"

def utc_now():
    return datetime.now(timezone.utc).isoformat()

def load_config():
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def print_targets(targets):
    print("\n현재 Chrome Beta 대상:")
    if not targets:
        print("  연결 가능한 페이지 탭이 없습니다.")
        return
    for i, target in enumerate(targets, 1):
        print(f"  [{i}] {target.get('title', '')} | {target.get('url', '')}")

def wait_for_enter(manager, player):
    print("\nV3 콘솔에서 Enter를 누르면 현재 세션을 종료합니다.", flush=True)
    while True:
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key in ("\r", "\n"):
                print()
                return "enter"
            if key == "\x03":
                raise KeyboardInterrupt
        manager.pump_events(timeout_ms=100)
        player.poll()

def main():
    print("=" * 64)
    print("          VideoInspector V3")
    print(" Browser Observation & Collection Audit")
    print("=" * 64)

    config = load_config()
    session_id = uuid.uuid4().hex
    session_dir = RESULTS_DIR / f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{session_id[:8]}"
    session_dir.mkdir(parents=True, exist_ok=True)
    timeline = TimelineCollector(session_id=session_id, output_dir=session_dir, config=config.get("collection", {}))
    manifest = {
        "session_id": session_id,
        "started_at": utc_now(),
        "operating_mode": "manual Chrome Beta CDP attach-only",
        "raw_event_policy": "lossless; repeated requests are never dropped, sampled, or replaced",
        "analysis_policy": "offline analysis is separate from raw collection",
        "results_directory": str(session_dir),
        "config": config,
    }
    (session_dir / "session_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    guard = PatternGuard(config["collection"], timeline)
    manager = BrowserManager(config["cdp"], timeline, guard)
    player = None
    exit_code = 0
    connected = False
    playwright = None
    stop_reason = "unknown"
    try:
        cdp_url = manager.cdp_url
        try:
            with urllib.request.urlopen(f"{cdp_url}/json/version", timeout=3) as response:
                cdp_info = json.loads(response.read().decode("utf-8", errors="replace"))
            print(f"\nCDP endpoint 확인: {cdp_url}")
            print(f"브라우저: {cdp_info.get('Browser', '정보 없음')}")
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
            print("\nChrome Beta CDP 연결 실패")
            print(f"대상: {cdp_url}")
            print(f"원인: {type(exc).__name__}: {exc}")
            print("\nCDP가 활성화된 Chrome Beta를 먼저 실행해야 합니다.")
            print("start_chrome_beta.bat으로 Chrome Beta를 실행한 뒤 다시 시도하세요.")
            timeline.emit("CDP_CHECK_FAILED", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
            exit_code = 1
            stop_reason = "cdp_check_failed"
            return exit_code
        try:
            playwright = sync_playwright().start()
            manager.connect(playwright)
            connected = True
        except Exception as exc:
            print("\nCDP 엔드포인트는 응답했지만 Playwright 연결에 실패했습니다.")
            print(f"대상: {cdp_url}")
            print(f"원인: {type(exc).__name__}: {exc}")
            timeline.emit("PLAYWRIGHT_CONNECT_FAILED", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
            exit_code = 1
            stop_reason = "playwright_connect_failed"
            return exit_code
        print_targets(manager.list_pages())
        print("\n연결 및 관찰을 시작했습니다.")
        print("Chrome Beta에서는 자유롭게:")
        print(" - 봇 체크")
        print(" - 클릭")
        print(" - 새 창/탭")
        print(" - 영상 재생/정지/seek")
        print(" - 새로고침")
        print(" - 다른 사이트 이동")
        print("을 수행할 수 있습니다.")
        player = PlayerObserver(manager, timeline, config["collection"])
        player.start()
        stop_reason = wait_for_enter(manager, player)
        timeline.emit("SESSION_STOP_REQUESTED", {"reason": stop_reason})
        print("[1/6] 세션 종료 요청을 기록했습니다.", flush=True)
    except KeyboardInterrupt:
        stop_reason = "keyboard_interrupt"
        timeline.emit("SESSION_STOP_REQUESTED", {"reason": stop_reason})
        print("\n[1/6] Ctrl+C로 세션 종료를 요청했습니다.", flush=True)
    except Exception as exc:
        stop_reason = "runtime_error"
        timeline.emit("SESSION_ERROR", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
        print(f"\n실행 중 오류: {type(exc).__name__}: {exc}", flush=True)
        exit_code = 1
    finally:
        print("\n---------------- 종료 처리 시작 ----------------", flush=True)
        if player is not None:
            try:
                player.stop()
                print("[2/6] PlayerObserver 종료 완료.", flush=True)
            except Exception as exc:
                exit_code = 1
                timeline.emit("PLAYER_STOP_ERROR", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
                print(f"[2/6] PlayerObserver 종료 오류: {type(exc).__name__}: {exc}", flush=True)
        else:
            print("[2/6] PlayerObserver가 시작되지 않았습니다.", flush=True)
        if connected:
            try:
                print("[3/6] Chrome Beta 브라우저는 종료하지 않고 V3 리스너만 분리합니다.", flush=True)
                manager.close()
                print(f"[3/6] 브라우저/탭 처리 및 V3 리스너 분리 완료. (진행 중 callback={manager.active_callbacks})", flush=True)
            except Exception as exc:
                exit_code = 1
                timeline.emit("BROWSER_DETACH_ERROR", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
                print(f"[3/6] 브라우저/탭 처리 오류: {type(exc).__name__}: {exc}", flush=True)
        else:
            print("[3/6] Playwright 연결이 없어서 브라우저 분리를 건너뜁니다.", flush=True)
        try:
            timeline.emit("COLLECTOR_SHUTDOWN_STARTED", {"reason": stop_reason})
            guard.close()
            timeline.emit("COLLECTOR_SHUTDOWN_COMPLETE", {"pattern_guard_closed": True, "raw_events_preserved": True})
            print("[4/6] Collector 종료 처리 완료.", flush=True)
        except Exception as exc:
            exit_code = 1
            timeline.emit("COLLECTOR_CLOSE_ERROR", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
            print(f"[4/6] Collector 종료 오류: {type(exc).__name__}: {exc}", flush=True)
        # Stop Playwright only after manager listeners are detached, but before
        # closing the event writer so any final transport callbacks cannot write
        # into a closed timeline file.
        if playwright is not None:
            try:
                playwright.stop()
                drained = manager.wait_for_callbacks(timeout_seconds=10.0)
                if drained:
                    print("Playwright 연결 종료 완료. callback 정리 완료.", flush=True)
                else:
                    active = manager.active_callbacks
                    timeline.emit("CALLBACK_DRAIN_TIMEOUT", {"active_callbacks": active, "timeout_seconds": 10.0}, severity="ERROR")
                    print(f"Playwright 연결 종료 완료. callback 정리 지연: {active}개", flush=True)
                    exit_code = 1
            except Exception as exc:
                timeline_error = f"{type(exc).__name__}: {exc}"
                print(f"Playwright 연결 종료 중 예외: {timeline_error}", flush=True)
                if type(exc).__name__ != "TargetClosedError":
                    exit_code = 1
        try:
            timeline.emit("SESSION_END", {"ended_at": utc_now(), "reason": stop_reason, "event_count_before_end": timeline.count})
            timeline.emit("DATA_FLUSH_STARTED", {"root_chunk_count": len(timeline.chunks) + 1, "event_count_before_flush": timeline.count})
            timeline.close()
            print("[5/6] 이벤트 flush, manifest.json 및 summary.json 저장 완료.", flush=True)
        except Exception as exc:
            exit_code = 1
            print(f"[5/6] 데이터 저장 오류: {type(exc).__name__}: {exc}", flush=True)
        try:
            print("[6/6] 수집 결과 오프라인 분석 및 보고서 생성 중...", flush=True)
            analysis_dir, analysis_summary = analyze_session(session_dir)
            print(f"[6/6] 분석 완료: {analysis_dir}", flush=True)
            print(f"       HTML 보고서: {analysis_dir / 'report.html'}", flush=True)
            print(f"       Markdown 보고서: {analysis_dir / 'report.md'}", flush=True)
            print(f"       이벤트={analysis_summary.get('event_count')} / 사이트={len(analysis_summary.get('sites', []))} / Player={analysis_summary.get('players')} / 미디어 후보={analysis_summary.get('media_request_candidates')}", flush=True)
        except Exception as exc:
            exit_code = 1
            timeline_error = f"{type(exc).__name__}: {exc}"
            print(f"[6/6] 분석/보고서 생성 오류: {timeline_error}", flush=True)
        print("-----------------------------------------------", flush=True)
        print(f"분석 종료: {'정상' if exit_code == 0 else '오류 포함'}", flush=True)
        print(f"결과 폴더: {session_dir}", flush=True)
    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
