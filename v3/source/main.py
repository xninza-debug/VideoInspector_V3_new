import json
import msvcrt
import time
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
from command_log import CommandLog
from separate_tab_analyzer import SeparateTabAnalyzer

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

def _format_bytes(value):
    value = float(value or 0)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:,.1f} {unit}"
        value /= 1024
    return f"{value:,.1f} GB"


def _render_live_status(timeline, started_at, rate):
    stats = timeline.stats_snapshot()
    elapsed = max(0.001, time.monotonic() - started_at)
    print("\x1b[2J\x1b[H", end="")
    print("=" * 72)
    print(" VideoInspector V3 — LIVE COLLECTION")
    print("=" * 72)
    print(f"경과 시간          : {int(elapsed // 60):02d}:{int(elapsed % 60):02d}")
    print(f"전체 이벤트        : {stats['event_count']:,}")
    print(f"이벤트 증가 속도   : {rate:,.1f} events/sec")
    print(f"누적 저장 용량     : {_format_bytes(stats['total_bytes'])}")
    print(f"  페이지 이벤트    : {stats['page_event_count']:,} / {_format_bytes(stats['page_bytes'])}")
    print(f"  세션 이벤트      : {stats['root_event_count']:,} / {_format_bytes(stats['root_bytes'])}")
    print(f"분할 기준          : {_format_bytes(stats['max_chunk_bytes'])} (JSONL 줄 경계)")
    print("-" * 72)
    print("이벤트 유형별 누적량 (상위 10)")
    for event_type, count in sorted(stats["event_type_counts"].items(), key=lambda item: item[1], reverse=True)[:10]:
        print(f"  {event_type[:34]:34s} {count:>9,}")
    print("-" * 72)
    print("페이지별 저장량 (상위 5)")
    for row in stats["pages"][:5]:
        url = row.get("page_url") or ""
        if len(url) > 78:
            url = url[:75] + "..."
        print(f"  {row['site']} | {row['events']:,} events | {_format_bytes(row['bytes'])}")
        print(f"    {url}")
    print("-" * 72)
    print("Enter = 수집 종료 | Ctrl+C = 안전 종료")
    print("화면은 자동 갱신됩니다. Chrome Beta는 종료되지 않습니다.", flush=True)


def wait_for_enter(manager, player, separate_tabs, timeline):
    print("\n수집 중입니다. Enter를 누르면 현재 세션을 종료합니다.", flush=True)
    started_at = time.monotonic()
    last_render = started_at
    last_count = timeline.count
    last_rate_time = started_at
    rate = 0.0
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
        separate_tabs.poll()
        now = time.monotonic()
        if now - last_render >= 1.5:
            count = timeline.count
            interval = max(0.001, now - last_rate_time)
            rate = (count - last_count) / interval
            _render_live_status(timeline, started_at, rate)
            last_count = count
            last_rate_time = now
            last_render = now

def main():
    command_log = CommandLog(RESULTS_DIR)
    session_dir = None
    print("=" * 64)
    print("          VideoInspector V3")
    try:
        version_lines = (Path(__file__).resolve().parent / "VERSION.txt").read_text(encoding="utf-8").splitlines()
        if len(version_lines) > 1:
            print(" " + version_lines[1])
    except Exception:
        print(" Build: VERSION_NOT_READ")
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
    separate_tabs = None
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
        print("분석할 사이트는 수집기 실행 전에 Chrome Beta에서 열어 두세요.")
        print("이제 영상 재생을 진행하세요. 필수 광고가 있으면 정상적인 재생 흐름도 관찰합니다.")
        print("초기 페이지 접근 전 네트워크 요청은 기록되지 않으며, 현재 페이지/플레이어 상태부터 관찰합니다.")
        print("광고 탭은 자동으로 닫지 않습니다. 필요한 관찰 후 Enter로 수집을 종료하세요.")
        print("수집 중 CMD에 이벤트 수·증가 속도·저장 용량·이벤트 유형이 표시됩니다.")
        player = PlayerObserver(manager, timeline, config["collection"])
        player.start()
        separate_tabs = SeparateTabAnalyzer(manager, timeline, config["collection"].get("separate_tab_analysis", {}))
        timeline.emit("SEPARATE_TAB_ANALYSIS_CONFIG", {
            "enabled": separate_tabs.enabled,
            "auto_open_video_frames": separate_tabs.auto_open_frames,
            "auto_open_episode_pages": separate_tabs.auto_open_episodes,
            "max_new_tabs_per_session": separate_tabs.max_new_tabs,
            "scan_interval_seconds": separate_tabs.interval,
            "policy": "original page remains primary; bounded same-context player-tab fallback occurs only after evidence-based interference diagnosis; episode links are discovered but not auto-opened by default"
        })
        print("독립 영상 탭 분석: 원본 페이지 우선, 방해 징후가 확인될 때만 별도 플레이어 탭으로 전환")
        stop_reason = wait_for_enter(manager, player, separate_tabs, timeline)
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
                print(f"[3/6] V3 리스너 분리 완료. (진행 중 callback={manager.active_callbacks})", flush=True)
                # Keep the CDP/Playwright transport alive while already-entered
                # network callbacks finish request.all_headers()/response metadata.
                drained_before_transport_stop = manager.wait_for_callbacks(timeout_seconds=15.0)
                if drained_before_transport_stop:
                    print("[3/6] 진행 중 네트워크 callback 정리 완료.", flush=True)
                else:
                    active = manager.active_callbacks
                    timeline.emit("CALLBACK_DRAIN_TIMEOUT_BEFORE_PLAYWRIGHT_STOP", {"active_callbacks": active, "timeout_seconds": 15.0}, severity="ERROR")
                    print(f"[3/6] callback 대기 시간 초과: {active}개", flush=True)
                    exit_code = 1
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
        log_path = command_log.finalize(session_dir)
        if log_path:
            print(f"CMD 기록 저장: {log_path}")
    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
