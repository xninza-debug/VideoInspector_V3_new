import json
import queue
import time
import threading
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path
import sys
import ctypes

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SHARED_PYTHON = PROJECT_ROOT / "04_SHARED" / "python"
if str(SHARED_PYTHON) not in sys.path:
    sys.path.insert(0, str(SHARED_PYTHON))

from playwright.sync_api import sync_playwright

from browser_manager import BrowserManager
from collectors.timeline import TimelineCollector
from collectors.pattern_guard import PatternGuard
from collectors.player_observer import PlayerObserver
from analyze_results import analyze as analyze_session
from command_log import CommandLog
from shutdown_status import ShutdownStatus
from separate_tab_analyzer import SeparateTabAnalyzer

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
RESULTS_DIR = PROJECT_ROOT / "results"

def utc_now():
    return datetime.now(timezone.utc).isoformat()

def mark_unclosed_previous_runs(results_dir):
    """Mark stale RUNNING sessions without falsely asserting why the process ended."""
    for manifest_path in Path(results_dir).glob("analysis_*/session_manifest.json"):
        try:
            payload = json.loads(manifest_path.read_text(encoding="utf-8"))
            if payload.get("status") == "RUNNING" and not payload.get("shutdown_completed_at_utc"):
                payload["status"] = "ABNORMAL_EXIT_DETECTED_CAUSE_UNKNOWN"
                payload["recovery_detected_at_utc"] = utc_now()
                manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
                # Reconcile durable RAW stop markers before assigning UNKNOWN.
                raw_stop = None
                for raw_file in manifest_path.parent.rglob("events_*.jsonl"):
                    try:
                        with raw_file.open("r", encoding="utf-8") as stream:
                            for line in stream:
                                if '"SESSION_STOP_REQUESTED"' in line or '"SESSION_END"' in line:
                                    try:
                                        ev = json.loads(line)
                                        raw_stop = ev
                                    except Exception:
                                        pass
                    except Exception:
                        pass
                stop_payload = (raw_stop or {}).get("data") or (raw_stop or {}).get("payload") or {}
                stop_reason = stop_payload.get("reason") or stop_payload.get("input_method")
                if stop_reason in ("CTRL_C_USER_INTERRUPT", "CTRL_C"):
                    classification, cause = "USER_INTERRUPT_FINALIZATION_INCOMPLETE", "CTRL_C_USER_INTERRUPT"
                elif stop_reason in ("ENTER_NORMAL", "ENTER"):
                    classification, cause = "USER_REQUESTED_NORMAL_STOP_FINALIZATION_INCOMPLETE", "ENTER_NORMAL"
                else:
                    classification, cause = "ABNORMAL_EXIT_OR_POWER_LOSS_OR_FORCED_CLOSE", "UNKNOWN"
                audit = {"session": manifest_path.parent.name, "detected_at_utc": utc_now(),
                         "classification": classification, "cause": cause,
                         "raw_stop_marker_found": bool(raw_stop),
                         "raw_stop_marker": raw_stop,
                         "note": "RAW에 종료 요청 기록이 있으면 그 요청 유형을 우선 표시합니다. 종료 완료 여부는 별도로 미완료로 남깁니다."}
                (manifest_path.parent / "recovery_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            continue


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


def _enable_virtual_terminal():
    if sys.platform == "win32":
        try:
            handle = ctypes.windll.kernel32.GetStdHandle(-11)
            mode = ctypes.c_uint()
            if ctypes.windll.kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                ctypes.windll.kernel32.SetConsoleMode(handle, mode.value | 0x0004)
        except Exception:
            pass

def _live_media_status(stats):
    counts = stats.get("event_type_counts", {})
    req = counts.get("NETWORK_REQUEST", 0)
    resp = counts.get("NETWORK_RESPONSE", 0)
    failed = counts.get("NETWORK_REQUEST_FAILED", 0)
    manifests = counts.get("MANIFEST_REQUEST_CANDIDATE", 0)
    media_req = counts.get("MEDIA_REQUEST_CANDIDATE", 0)
    key_req = counts.get("KEY_REQUEST_CANDIDATE", 0)
    manifest_ok = counts.get("MANIFEST_RESPONSE_HTTP_2XX", 0)
    media_ok = counts.get("MEDIA_RESPONSE_HTTP_2XX", 0)
    key_denied = sum(v for k, v in counts.items() if k.startswith("KEY_RESPONSE_HTTP_401") or k.startswith("KEY_RESPONSE_HTTP_403"))
    candidate_count = manifests + media_req
    if key_denied:
        state, reason = "BLOCKED", "KEY endpoint returned HTTP 401/403; no access-control bypass"
    elif manifest_ok or media_ok:
        state, reason = "READY", "Successful manifest/media response observed; download not yet verified"
    elif candidate_count:
        state, reason = "DETECTING", "Media request candidate observed; waiting for successful response"
    else:
        state, reason = "NO CANDIDATE", "No manifest or media request candidate observed yet"
    return state, reason, req, resp, failed, manifests, media_req, key_req


def _render_live_status(timeline, started_at, rate):
    _enable_virtual_terminal()
    stats = timeline.stats_snapshot()
    elapsed = max(0.001, time.monotonic() - started_at)
    state, reason, req, resp, failed, manifests, media_req, key_req = _live_media_status(stats)
    color_codes = {"READY": "92", "BLOCKED": "91", "DETECTING": "93", "NO CANDIDATE": "90"}
    color = color_codes.get(state, "97")
    print("\x1b[2J\x1b[H", end="")
    print("=" * 72)
    print(" VideoInspector V3 — LIVE COLLECTION / DOWNLOAD READINESS")
    print("=" * 72)
    print(f"\x1b[{color};1m STATUS: {state} \x1b[0m")
    print(f" 판정 근거: {reason}")
    print(f" 네트워크 REQ={req:,} RESP={resp:,} FAIL={failed:,} | MANIFEST={manifests:,} MEDIA={media_req:,} KEY={key_req:,}")
    print(" READY는 후보/응답 확인일 뿐 다운로드 성공을 뜻하지 않습니다.")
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
    """Read a complete Enter line on a daemon thread while the CDP loop keeps pumping.

    msvcrt.kbhit/getwch behaved inconsistently across some CMD launch contexts.
    input() uses the console's normal line discipline and avoids consuming Enter
    during the live-screen redraw. Ctrl+C remains handled by the main thread.
    """
    stop_queue = queue.Queue(maxsize=1)
    def _read_stop_line():
        try:
            input("\n수집 중입니다. Enter를 누르면 현재 세션을 종료합니다: ")
            stop_queue.put("ENTER_NORMAL")
        except (EOFError, OSError):
            stop_queue.put("INPUT_CLOSED")
    reader = threading.Thread(target=_read_stop_line, name="V3-Enter-Reader", daemon=True)
    reader.start()
    started_at = time.monotonic()
    last_render = started_at
    last_count = timeline.count
    last_rate_time = started_at
    rate = 0.0
    _render_live_status(timeline, started_at, rate)
    while True:
        try:
            stop_reason = stop_queue.get_nowait()
            if stop_reason == "ENTER_NORMAL":
                print("\nEnter 입력을 확인했습니다.", flush=True)
                return stop_reason
            if stop_reason == "INPUT_CLOSED":
                raise RuntimeError("Console input closed before normal stop was requested")
        except queue.Empty:
            pass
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
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    mark_unclosed_previous_runs(RESULTS_DIR)
    command_log = CommandLog(RESULTS_DIR)
    session_dir = None
    print("=" * 64)
    print("          VideoInspector V3")
    try:
        version_lines = (PROJECT_ROOT / "VERSION.txt").read_text(encoding="utf-8").splitlines()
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
        "schema": "VideoInspector V3 session manifest v2",
        "schema_version": 2,
        "session_id": session_id,
        "started_at": utc_now(),
        "status": "RUNNING",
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
    stop_requested_at = None
    shutdown_report = None
    try:
        cdp_url = manager.cdp_url
        try:
            with urllib.request.urlopen(f"{cdp_url}/json/version", timeout=3) as response:
                cdp_info = json.loads(response.read().decode("utf-8", errors="replace"))
            print(f"\nCDP endpoint 확인: {cdp_url}")
            print(f"브라우저: {cdp_info.get('Browser', '정보 없음')}")
            try:
                from environment_snapshot import write_environment
                write_environment(session_dir, cdp_info, config)
            except Exception as env_exc:
                timeline.emit("ENVIRONMENT_SNAPSHOT_ERROR", {"error": str(env_exc)[:500]}, severity="WARNING")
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
        print("영상 재생을 시작하면 실제 네트워크 이벤트를 기준으로 후보 상태가 갱신됩니다.")
        print("20초 고정 재생이나 자동 종료 조건은 없습니다. 필요한 만큼 관찰한 뒤 Enter로 종료하세요.")
        print("초기 페이지 접근 전 네트워크 요청은 기록되지 않으며, 현재 페이지/플레이어 상태부터 관찰합니다.")
        print("광고 탭은 자동으로 닫지 않습니다. 필요한 관찰 후 Enter로 수집을 종료하세요.")
        print("수집 중 CMD에 이벤트 수·증가 속도·저장 용량·이벤트 유형이 표시됩니다.")
        player = PlayerObserver(manager, timeline, config["collection"])
        player.start()
        separate_tabs = SeparateTabAnalyzer(manager, timeline, {"enabled": False})
        timeline.emit("SEPARATE_TAB_ANALYSIS_CONFIG", {
            "enabled": False, "auto_open_video_frames": False,
            "auto_open_episode_pages": False, "max_new_tabs_per_session": 0,
            "policy": "DISABLED_BY_USER_REQUIREMENT; V3 observes site-created tabs only and never creates/navigates tabs"
        })
        print("탭 관찰: 사이트가 직접 연 탭만 관찰합니다. V3는 새 탭을 만들거나 이동시키지 않습니다.")
        stop_reason = wait_for_enter(manager, player, separate_tabs, timeline)
        stop_requested_at = utc_now()
        timeline.emit("SESSION_STOP_REQUESTED", {"reason": stop_reason, "requested_at_utc": stop_requested_at, "input_method": "ENTER"})
        print("[1/6] Enter 정상 종료 요청을 기록했습니다.", flush=True)
    except KeyboardInterrupt:
        stop_reason = "CTRL_C_USER_INTERRUPT"
        stop_requested_at = utc_now()
        timeline.emit("SESSION_STOP_REQUESTED", {"reason": stop_reason, "requested_at_utc": stop_requested_at, "input_method": "CTRL_C"})
        print("\n[1/6] Ctrl+C 사용자 중단 요청을 기록했습니다.", flush=True)
    except Exception as exc:
        stop_reason = "runtime_error"
        timeline.emit("SESSION_ERROR", {"error_type": type(exc).__name__, "error": str(exc)}, severity="ERROR")
        print(f"\n실행 중 오류: {type(exc).__name__}: {exc}", flush=True)
        exit_code = 1
    finally:
        request_label = "Enter 정상 종료" if stop_reason == "ENTER_NORMAL" else ("Ctrl+C 사용자 중단" if stop_reason == "CTRL_C_USER_INTERRUPT" else "오류/연결 종료")
        shutdown_status = ShutdownStatus(request_label)
        shutdown_status.start()
        shutdown_status.stage("관찰기 종료", "PlayerObserver 및 브라우저 리스너 정리")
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
                shutdown_status.stage("브라우저 리스너 분리", "Chrome Beta는 유지하고 V3 연결만 정리")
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
            shutdown_status.stage("RAW 이벤트 저장", "수집기 종료 및 이벤트 flush")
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
            shutdown_status.stage("ANALYSIS / 보고서 생성", "오프라인 분석 실행 중")
            print("[6/6] 수집 결과 오프라인 분석 및 보고서 생성 중...", flush=True)
            analysis_done = threading.Event()
            def _analysis_heartbeat():
                began = time.monotonic()
                while not analysis_done.wait(5):
                    elapsed = int(time.monotonic() - began)
                    warning = " [지연 확인 필요]" if elapsed >= 60 else ""
                    print(f"[분석 진행 중] {elapsed}초 경과 | 보고서 생성 중{warning}", flush=True)
            heartbeat = threading.Thread(target=_analysis_heartbeat, daemon=True)
            heartbeat.start()
            try:
                analysis_dir, analysis_summary = analyze_session(session_dir)
            except KeyboardInterrupt:
                # RAW has already been flushed and closed above. Keep shutdown
                # finalization alive and make this analysis explicitly resumable.
                exit_code = 2
                interrupted_at = utc_now()
                (session_dir / "analysis_run_status.json").write_text(json.dumps({
                    "status": "INTERRUPTED_RAW_PRESERVED_ANALYSIS_INCOMPLETE",
                    "interrupted_at_utc": interrupted_at,
                    "reason": "CTRL_C_DURING_OFFLINE_ANALYSIS",
                    "raw_collection_closed": True,
                    "resume_instruction": "메인 메뉴의 9번 이전 분석 재실행을 선택하세요."
                }, ensure_ascii=False, indent=2), encoding="utf-8")
                print("[6/6] 분석만 중단되었습니다. RAW 저장은 완료되어 보존됩니다.", flush=True)
                print("       메인 메뉴 9번에서 해당 세션의 분석을 다시 실행할 수 있습니다.", flush=True)
                analysis_dir, analysis_summary = None, {}
            finally:
                analysis_done.set()
                heartbeat.join(timeout=1)
            if analysis_dir is not None:
                print(f"[6/6] 분석 완료: {analysis_dir}", flush=True)
                print(f"       HTML 보고서: {analysis_dir / 'report.html'}", flush=True)
                print(f"       Markdown 보고서: {analysis_dir / 'report.md'}", flush=True)
                print(f"       이벤트={analysis_summary.get('event_count')} / 사이트={len(analysis_summary.get('sites', []))} / Player={analysis_summary.get('players')} / 미디어 후보={analysis_summary.get('media_request_candidates')}", flush=True)
        except Exception as exc:
            exit_code = 1
            timeline_error = f"{type(exc).__name__}: {exc}"
            print(f"[6/6] 분석/보고서 생성 오류: {timeline_error}", flush=True)
        shutdown_status.stage("최종 결과 저장", "SUMMARY 및 실행 manifest 기록")
        print("-----------------------------------------------", flush=True)
        print(f"분석 종료: {'정상' if exit_code == 0 else '오류 포함'}", flush=True)
        print(f"결과 폴더: {session_dir}", flush=True)
        log_path = command_log.finalize(session_dir)
        if log_path:
            print(f"CMD 기록 저장: {log_path}")
        # Standard module artifact layout without moving or duplicating the authoritative V43 RAW streams.
        if session_dir is not None:
            try:
                raw_dir = session_dir / "RAW"
                summary_dir = session_dir / "SUMMARY"
                raw_dir.mkdir(exist_ok=True)
                summary_dir.mkdir(exist_ok=True)
                raw_files = sorted(str(p.relative_to(session_dir)) for p in session_dir.rglob("events_*.jsonl"))
                (raw_dir / "index.json").write_text(json.dumps({
                    "schema": "V3 module RAW index v1",
                    "storage_policy": "Original lossless event streams remain in the V43 root/site layout; this index avoids duplicating large RAW files.",
                    "event_files": raw_files,
                    "events_manifest": str(session_dir / "events_manifest.json"),
                    "event_count": getattr(timeline, "count", None),
                }, ensure_ascii=False, indent=2), encoding="utf-8")
                source_summary = session_dir / "summary.json"
                if source_summary.exists():
                    (summary_dir / "summary.json").write_text(source_summary.read_text(encoding="utf-8"), encoding="utf-8")
                else:
                    (summary_dir / "summary.json").write_text(json.dumps({
                        "module": "ANALYZER", "status": "INCOMPLETE", "exit_code": exit_code,
                        "note": "Analyzer ended before the standard timeline summary was produced.",
                        "raw_index": str(raw_dir / "index.json")
                    }, ensure_ascii=False, indent=2), encoding="utf-8")
                original_manifest_path = session_dir / "session_manifest.json"
                original_manifest = json.loads(original_manifest_path.read_text(encoding="utf-8")) if original_manifest_path.exists() else {}
                ended_at_utc = utc_now()
                analysis_status_path = session_dir / "analysis_run_status.json"
                analysis_status_value = "COMPLETED"
                if analysis_status_path.exists():
                    try:
                        analysis_status_value = json.loads(analysis_status_path.read_text(encoding="utf-8")).get("status", "UNKNOWN")
                    except Exception:
                        analysis_status_value = "STATUS_FILE_UNREADABLE"
                original_manifest.update({"ended_at_utc": ended_at_utc, "status": "COMPLETED" if exit_code == 0 else "COMPLETED_WITH_ERRORS", "analysis_status": analysis_status_value, "exit_code": exit_code, "stop_reason": stop_reason, "stop_requested_at_utc": stop_requested_at, "stop_input_method": ("ENTER" if stop_reason == "ENTER_NORMAL" else ("CTRL_C" if stop_reason == "CTRL_C_USER_INTERRUPT" else "ERROR_OR_EARLY_EXIT")), "shutdown_completed_at_utc": ended_at_utc, "shutdown_result": "COMPLETED" if exit_code == 0 else "COMPLETED_WITH_ERRORS"})
                original_manifest_path.write_text(json.dumps(original_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
                run_manifest = {
                    "schema": "VideoInspector V3 module run manifest v1",
                    "module": "ANALYZER", "run_id": session_dir.name,
                    "started_at_utc": original_manifest.get("started_at"),
                    "ended_at_utc": original_manifest.get("ended_at_utc"),
                    "status": "COMPLETED" if exit_code == 0 else "COMPLETED_WITH_ERRORS",
                    "raw_index": str(raw_dir / "index.json"),
                    "analysis_directory": str(session_dir / "analysis"),
                    "summary": str(summary_dir / "summary.json"),
                    "console_log": str(log_path) if log_path else None,
                }
                (session_dir / "module_run_manifest.json").write_text(json.dumps(run_manifest, ensure_ascii=False, indent=2), encoding="utf-8")
                print(f"표준 결과 구조: RAW / analysis / SUMMARY ({session_dir})")
            except Exception as artifact_exc:
                print(f"표준 결과 구조 생성 경고: {type(artifact_exc).__name__}: {artifact_exc}")
        shutdown_report = shutdown_status.finish("완료" if exit_code == 0 else "오류 포함")
        if session_dir is not None:
            try:
                (session_dir / "shutdown_report.json").write_text(json.dumps({**shutdown_report, "requested_at_utc": stop_requested_at, "stop_reason": stop_reason, "stop_requested_at_utc": stop_requested_at, "exit_code": exit_code}, ensure_ascii=False, indent=2), encoding="utf-8")
            except Exception as report_exc:
                print(f"종료 보고서 저장 실패: {type(report_exc).__name__}: {report_exc}", flush=True)
    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
