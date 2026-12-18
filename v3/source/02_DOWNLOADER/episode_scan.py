from __future__ import annotations
import json, sys
from pathlib import Path
from datetime import datetime, timezone
from episode_manager import parse_episode_identity

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
MEDIA_SUFFIXES = (".m3u8", ".mpd", ".mp4", ".webm", ".m4v", ".ts", ".m4s", ".cmfv", ".cmfa", ".mp3", ".m4a")
MEDIA_MIMES = ("mpegurl", "dash+xml", "video/", "audio/", "video/mp2t", "iso.segment")

def is_media(url, mime=""):
    u = (url or "").lower().split("?", 1)[0]; m = (mime or "").lower()
    return u.endswith(MEDIA_SUFFIXES) or any(x in m for x in MEDIA_MIMES)

def main():
    try: from playwright.sync_api import sync_playwright
    except Exception as exc: print(f"[ERROR] Playwright import failed: {exc}"); return 2
    sessions = sorted([p for p in RESULTS.glob("analysis_*") if p.is_dir()], key=lambda p: p.stat().st_mtime, reverse=True)
    if not sessions: print(f"분석 세션이 없습니다: {RESULTS}"); return 1
    print("회차 링크가 수집된 분석 세션 선택")
    for i, s in enumerate(sessions, 1): print(f"{i}. {s.name}")
    raw = input("번호 (0=취소): ").strip()
    if raw == "0": return 0
    if not raw.isdigit() or not 1 <= int(raw) <= len(sessions): return 2
    session = sessions[int(raw)-1]; report = session / "analysis" / "separate_tab_analysis.json"
    if not report.exists(): print(f"회차 후보 보고서 없음: {report}"); return 3
    payload = json.loads(report.read_text(encoding="utf-8")); episodes = payload.get("episode_link_candidates", [])
    unique, seen = [], set()
    for row in episodes:
        if not isinstance(row, dict): continue
        url = row.get("url") or row.get("href") or row.get("target_url")
        if url and url not in seen: seen.add(url); unique.append(row)
    if not unique: print("회차 링크 후보가 없습니다."); return 4
    print(f"회차 링크 {len(unique)}개. Chrome Beta CDP에 연결합니다.")
    print("로그인/접근 및 재생은 사용자가 직접 처리합니다. 인증·DRM·접근제한 우회는 하지 않습니다.")
    captured = []; completed = 0; interrupted = False
    out = session / "analysis" / "episode_media_scan.json"
    def save(status):
        out.parent.mkdir(parents=True, exist_ok=True)
        body = {"schema":"V3 episode media scan v3", "created_at_utc":datetime.now(timezone.utc).isoformat(),
                "analysis_session":session.name, "status":status, "candidate_count":len(captured), "items":captured,
                "completed_episode_count":completed, "total_episode_count":len(unique)}
        tmp = out.with_suffix(".json.tmp"); tmp.write_text(json.dumps(body, ensure_ascii=False, indent=2), encoding="utf-8"); tmp.replace(out)
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
            context = browser.contexts[0] if browser.contexts else browser.new_context()
            for i, ep in enumerate(unique, 1):
                url = ep.get("url") or ep.get("href") or ep.get("target_url")
                label = str(ep.get("label") or ep.get("text") or ep.get("title") or f"회차 후보 {i}")
                season, number = parse_episode_identity(label, url)
                print(f"\n[{i}/{len(unique)}] {label}\n{url}")
                page = context.new_page(); found = {}
                def on_request(req):
                    if not is_media(req.url): return
                    try:
                        h = req.all_headers(); found[req.url] = {"url":req.url, "mime":"", "http":None,
                          "category":"MEDIA_EPISODE_PAGE_SCAN", "page_url":url, "page_title":label, "video_title":label,
                          "request_context":{"referer":h.get("referer"), "origin":h.get("origin"), "user_agent":h.get("user-agent"),
                                             "cookie_present":bool(h.get("cookie")), "cookie_names":sorted([x.split("=",1)[0] for x in h.get("cookie","").split(";") if "=" in x])},
                          "episode_url":url, "episode_title":label, "season":season, "episode_number":number,
                          "episode_mapping_status":"DIRECT_PAGE_SCAN"}
                    except Exception: pass
                def on_response(resp):
                    try:
                        mime = resp.headers.get("content-type", "")
                        if not is_media(resp.url, mime): return
                        item = found.setdefault(resp.url, {"url":resp.url, "page_url":url, "page_title":label, "video_title":label,
                            "episode_url":url, "episode_title":label, "season":season, "episode_number":number,
                            "episode_mapping_status":"DIRECT_PAGE_SCAN", "request_context":{}})
                        item.update({"mime":mime, "http":resp.status})
                    except Exception: pass
                page.on("request", on_request); page.on("response", on_response)
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=30000)
                    print(f"페이지 제목: {page.title()} | 재생을 확인하고 기다립니다.")
                    action = input("재생 확인 후 Enter / 이 회차 건너뛰기 s: ").strip().lower()
                    if action == "s": print("회차 건너뜀")
                except KeyboardInterrupt: raise
                except Exception as exc: print(f"페이지 관찰 경고: {type(exc).__name__}: {exc}")
                finally:
                    captured.extend(found.values())
                    try: page.close()
                    except Exception: pass
                completed += 1; save("IN_PROGRESS")
                print(f"회차 미디어 후보 {len(found)}개 | 누적 {len(captured)}개")
    except KeyboardInterrupt:
        interrupted = True; print("\n중단 감지: 지금까지 관찰한 회차 데이터를 저장합니다.")
    save("INTERRUPTED_PARTIAL_PRESERVED" if interrupted else "COMPLETED")
    print(f"저장: {out}\n후보: {len(captured)}개")
    if interrupted: return 130
    input("Enter를 누르면 종료합니다."); return 0

if __name__ == "__main__": raise SystemExit(main())
