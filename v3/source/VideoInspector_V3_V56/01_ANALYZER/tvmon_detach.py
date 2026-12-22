"""TVMON / AV19 player tab detacher.

Arms against the already-open TVMON or AV19 page, then opens the first credible
player iframe document in a new tab in the same Chrome CDP context. This is
only a normal same-session navigation: it does not bypass login, access
controls, anti-bot challenges, DRM, or playback restrictions.
"""
from __future__ import annotations

import json
import queue
import threading
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
CDP = "http://127.0.0.1:9222"
AD_HOST_PARTS = (
    "doubleclick.", "googlesyndication.", "googleadservices.",
    "adservice.", "adnxs.", "taboola.", "outbrain.", "popads.",
    "popcash.", "trafficjunky.", "exoclick.",
)
PLAYER_WORDS = ("player", "embed", "video", "watch", "stream", "iframe", "play")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def host_of(url: str) -> str:
    try:
        return (urlsplit(url).hostname or "").lower()
    except Exception:
        return ""


def is_http_url(url: str) -> bool:
    return isinstance(url, str) and url.startswith(("http://", "https://"))


def candidate_score(url: str, width: int = 0, height: int = 0, source_host: str = "") -> int:
    """Rank likely player frames; never treat this heuristic as proof."""
    if not is_http_url(url):
        return -10_000
    host = host_of(url)
    if any(part in host for part in AD_HOST_PARTS):
        return -10_000
    score = 0
    lowered = url.lower()
    if any(word in lowered for word in PLAYER_WORDS):
        score += 5
    if width >= 300 and height >= 150:
        score += 8
    if width >= 500 and height >= 250:
        score += 4
    if source_host and host and host != source_host:
        score += 2
    if host == source_host:
        score += 1
    return score


def iframe_dimensions(page, url: str) -> tuple[int, int]:
    try:
        rows = page.locator("iframe").evaluate_all(
            "els => els.map(e => ({src:e.src||'', w:Math.round(e.getBoundingClientRect().width), "
            "h:Math.round(e.getBoundingClientRect().height)}))"
        )
        exact = [r for r in rows if r.get("src") == url]
        if exact:
            return int(exact[0].get("w") or 0), int(exact[0].get("h") or 0)
    except Exception:
        pass
    return 0, 0


def main() -> int:
    RESULTS.mkdir(parents=True, exist_ok=True)
    run_dir = RESULTS / f"tvmon_detach_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}"
    run_dir.mkdir(parents=True, exist_ok=True)
    status_path = run_dir / "detach_status.json"
    status = {
        "mode": "TVMON_AV19_PLAYER_DETACH_ONLY",
        "started_at_utc": utc_now(),
        "status": "STARTING",
        "same_cdp_context": True,
        "analysis_enabled": False,
        "source_url": None,
        "player_url": None,
        "new_tab_url": None,
        "opened": False,
        "note": "Normal same-session tab navigation only; no access-control or DRM bypass.",
    }

    def save():
        status["updated_at_utc"] = utc_now()
        status_path.write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=" * 68)
    print("TVMON ONLY - PLAYER DETACH (51)")
    print("=" * 68)
    print("기존 Chrome Beta CDP 세션에 연결합니다. 브라우저는 새로 실행하지 않습니다.")
    print("분석·네트워크 수집은 하지 않습니다. 플레이어 새 탭 분리만 수행합니다.")

    with sync_playwright() as pw:
        browser = pw.chromium.connect_over_cdp(CDP)
        if not browser.contexts:
            raise RuntimeError("CDP browser context not found")
        context = browser.contexts[0]
        supported_pages = [p for p in context.pages if not p.is_closed() and any(tag in host_of(p.url) for tag in ("tvmon", "av19"))]
        if not supported_pages:
            print("열려 있는 TVMON 또는 AV19 페이지가 없습니다. 해당 사이트의 일반 페이지를 먼저 열어주세요.")
            return 2
        if len(supported_pages) == 1:
            source = supported_pages[0]
        else:
            print("\n[열려 있는 TVMON 페이지]")
            for idx, page in enumerate(supported_pages, 1):
                try:
                    title = page.title()
                except Exception:
                    title = ""
                print(f"{idx}. {title[:60]} | {page.url}")
            raw = input("감시할 TVMON / AV19 페이지 번호: ").strip()
            if not raw.isdigit() or not (1 <= int(raw) <= len(supported_pages)):
                print("취소했습니다.")
                return 0
            source = supported_pages[int(raw) - 1]

        source_url_at_arm = source.url
        status["source_url"] = source_url_at_arm
        status["status"] = "ARMED"
        save()
        print("\n[51 준비 완료]")
        print("이제 선택한 TVMON / AV19 페이지에서 원하는 영상을 클릭하세요.")
        print("플레이어 iframe 문서가 나타나면 자동으로 같은 세션의 새 탭에서 엽니다.")
        print("새 탭이 열리면 기존 TVMON 탭은 그대로 유지됩니다.")
        print("중지하려면 이 창에서 Enter를 누르세요.\n")

        pending: queue.Queue[tuple[str, str]] = queue.Queue()
        seen_urls: set[str] = set()
        opened_pages = []
        stop_input: queue.Queue[bool] = queue.Queue(maxsize=1)
        threading.Thread(target=lambda: (input(), stop_input.put(True)), daemon=True).start()

        def enqueue(url: str, origin: str):
            if not is_http_url(url) or url in seen_urls:
                return
            seen_urls.add(url)
            pending.put((url, origin))

        def on_request(request):
            try:
                if request.resource_type != "document" or not request.is_navigation_request():
                    return
                frame = request.frame
                if frame == source.main_frame:
                    return
                url = request.url
                width, height = iframe_dimensions(source, url)
                score = candidate_score(url, width, height, host_of(source.url))
                if score >= 5:
                    enqueue(url, "iframe_document_request")
            except Exception:
                return

        def on_frame_navigated(frame):
            try:
                if frame == source.main_frame:
                    return
                url = frame.url
                width, height = iframe_dimensions(source, url)
                score = candidate_score(url, width, height, host_of(source.url))
                if score >= 5:
                    enqueue(url, "iframe_frame_navigation")
            except Exception:
                return

        source.on("request", on_request)
        source.on("framenavigated", on_frame_navigated)

        # Also handle a player iframe that was already present when 51 was started.
        try:
            existing = source.locator("iframe").evaluate_all(
                "els => els.map(e => ({url:e.src||'', w:Math.round(e.getBoundingClientRect().width), "
                "h:Math.round(e.getBoundingClientRect().height)}))"
            )
            ranked = sorted(
                existing,
                key=lambda r: candidate_score(r.get("url", ""), int(r.get("w") or 0), int(r.get("h") or 0), host_of(source.url)),
                reverse=True,
            )
            if ranked:
                first = ranked[0]
                if candidate_score(first.get("url", ""), int(first.get("w") or 0), int(first.get("h") or 0), host_of(source.url)) >= 5:
                    enqueue(first["url"], "iframe_present_when_armed")
        except Exception:
            pass

        deadline = time.monotonic() + 300
        while time.monotonic() < deadline:
            if not stop_input.empty():
                break
            try:
                url, origin = pending.get_nowait()
            except queue.Empty:
                try:
                    source.wait_for_timeout(100)
                except Exception:
                    time.sleep(0.1)
                continue

            # First credible player frame wins; no repeated tabs or analysis collection.
            status["status"] = "OPENING_PLAYER_TAB"
            status["player_url"] = url
            status["capture_trigger"] = origin
            save()
            try:
                player_tab = context.new_page()
                # A normal Referer context plus the existing browser context; cookies remain
                # those already available to this user's Chrome profile.
                try:
                    player_tab.set_extra_http_headers({"Referer": source_url_at_arm})
                except Exception:
                    pass
                player_tab.goto(url, wait_until="domcontentloaded", timeout=20000)
                opened_pages.append(player_tab)
                status["status"] = "PLAYER_TAB_OPENED"
                status["new_tab_url"] = player_tab.url
                status["opened"] = True
                status["opened_at_utc"] = utc_now()
                save()
                print("\n[새 탭 열기 완료]")
                print(f"플레이어 주소: {url}")
                print(f"새 탭 주소: {player_tab.url}")
                print("영상 재생 여부를 확인하세요. 원본 사이트 탭은 유지됩니다.")
                # One-shot by design: stop after the first candidate tab is opened.
                break
            except Exception as exc:
                status["status"] = "PLAYER_TAB_OPEN_FAILED"
                status["open_error"] = f"{type(exc).__name__}: {exc}"
                save()
                print(f"새 탭 열기 실패: {type(exc).__name__}: {exc}")
                print("사이트의 정상 세션/참조 페이지 조건 때문에 단독 열기가 거부됐을 수 있습니다.")
                break

        source.remove_listener("request", on_request)
        source.remove_listener("framenavigated", on_frame_navigated)
        if status["status"] == "ARMED":
            status["status"] = "STOPPED_NO_PLAYER_CAPTURED"
        elif status["status"] == "PLAYER_TAB_OPENED":
            status["status"] = "PLAYER_TAB_OPENED_USER_CHECK_REQUIRED"
        status["ended_at_utc"] = utc_now()
        save()
        print("\n51 종료. Chrome과 기존 사이트 탭은 닫지 않았습니다.")
        print(f"상태 파일: {status_path}")
        return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\n사용자 중단. Chrome은 닫지 않았습니다.")
        raise SystemExit(130)
    except Exception as exc:
        print(f"오류: {type(exc).__name__}: {exc}")
        raise SystemExit(1)
