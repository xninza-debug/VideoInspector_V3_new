"""TVMON-only standalone player-tab observer (authorized browser session only).

Opens a user-selected player iframe in a separate tab in the already attached
Chrome Beta context, then records request/response/player metadata. It does not
bypass authentication, anti-bot controls, DRM, or other access restrictions.
"""
from __future__ import annotations
import json, time, uuid, queue, threading, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
CDP = "http://127.0.0.1:9222"


def now(): return datetime.now(timezone.utc).isoformat()
def host(url):
    try: return (urlsplit(url).hostname or "").lower()
    except Exception: return ""
def write_json(path, data): path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    session = RESULTS / f"tvmon_only_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
    session.mkdir(parents=True, exist_ok=True)
    events_path = session / "events.jsonl"
    manifest = {"mode":"TVMON_ONLY_STANDALONE_PLAYER", "started_at_utc":now(), "status":"RUNNING", "cdp":CDP}
    write_json(session / "session_manifest.json", manifest)
    print("="*68); print("TVMON ONLY - STANDALONE PLAYER ANALYSIS"); print("="*68)
    print("기존 Chrome Beta CDP 세션에 연결합니다. 브라우저를 새로 실행하지 않습니다.")
    with sync_playwright() as pw:
        browser = pw.chromium.connect_over_cdp(CDP)
        contexts = browser.contexts
        if not contexts: raise RuntimeError("CDP browser context not found")
        context = contexts[0]
        pages = [p for p in context.pages if not p.is_closed()]
        if not pages: raise RuntimeError("열린 브라우저 페이지가 없습니다.")
        print("\n[현재 페이지]")
        for i,p in enumerate(pages,1): print(f"{i}. {p.title()[:70]} | {p.url}")
        raw = input("TVMON 원본 페이지 번호 (Enter=취소): ").strip()
        if not raw: return 0
        source = pages[int(raw)-1]
        if "tvmon" not in host(source.url):
            print("선택한 페이지 주소에서 TVMON 도메인을 확인하지 못했습니다.")
            print("TVMON 페이지를 선택한 뒤 5-1을 다시 실행하세요.")
            return 3
        frames=[]
        for fr in source.frames:
            u=fr.url
            if u.startswith(("http://","https://")) and fr != source.main_frame:
                frames.append({"url":u,"name":fr.name,"host":host(u)})
        # Also collect iframe attributes, including frames not yet attached.
        try:
            dom = source.locator("iframe").evaluate_all("els => els.map(e => ({url:e.src||'', title:e.title||'', id:e.id||'', width:e.clientWidth||0, height:e.clientHeight||0}))")
        except Exception: dom=[]
        seen={x['url'] for x in frames}
        for row in dom:
            if row.get('url') and row['url'] not in seen:
                frames.append({**row,"host":host(row['url']),"name":""}); seen.add(row['url'])
        frames=[x for x in frames if x.get('url','').startswith(('http://','https://'))]
        write_json(session/"source_frames.json", {"source_url":source.url,"frames":frames,"dom_iframes":dom})
        if not frames:
            print("플레이어 후보 Frame을 찾지 못했습니다. 원본 페이지 관찰 결과만 저장합니다.")
            manifest.update(status="NO_PLAYER_FRAME_FOUND", ended_at_utc=now()); write_json(session/"session_manifest.json",manifest); return 2
        print("\n[플레이어 Frame 후보]")
        for i,row in enumerate(frames,1): print(f"{i}. {row.get('host')} | {row['url'][:180]}")
        raw=input("새 탭으로 열 플레이어 번호 (Enter=취소): ").strip()
        if not raw: return 0
        chosen=frames[int(raw)-1]
        player_page=context.new_page()
        records=[]
        def log(kind, payload):
            row={"ts_utc":now(),"type":kind,**payload}; records.append(row)
            with events_path.open('a',encoding='utf-8') as f: f.write(json.dumps(row,ensure_ascii=False)+"\n")
        player_page.on("request", lambda r: log("REQUEST", {"url":r.url,"method":r.method,"resource_type":r.resource_type,"frame_url":r.frame.url if r.frame else None}))
        player_page.on("response", lambda r: log("RESPONSE", {"url":r.url,"status":r.status,"content_type":r.headers.get('content-type'),"content_length":r.headers.get('content-length')}))
        player_page.on("requestfailed", lambda r: log("REQUEST_FAILED", {"url":r.url,"failure":r.failure}))
        # Preserve ordinary same-session cookies; pass source Referer as navigation context.
        try: player_page.set_extra_http_headers({"Referer":source.url})
        except Exception: pass
        log("PLAYER_TAB_OPEN_REQUEST", {"source_url":source.url,"player_url":chosen['url']})
        try:
            player_page.goto(chosen['url'],wait_until="domcontentloaded",timeout=30000)
            log("PLAYER_TAB_OPENED", {"url":player_page.url,"title":player_page.title()})
        except Exception as exc:
            log("PLAYER_TAB_OPEN_FAILED", {"url":chosen['url'],"error_type":type(exc).__name__,"error":str(exc)})
            print(f"새 탭 열기 실패: {type(exc).__name__}: {exc}")
        print("\n새 탭에서 플레이어가 정상 재생되는지 확인하세요.")
        print("재생이 허용되는 콘텐츠라면 직접 재생을 시작한 뒤 Enter를 누르세요.")
        input("관찰 종료: Enter: ")
        try:
            snapshot=player_page.evaluate("""() => ({url:location.href,title:document.title,videos:[...document.querySelectorAll('video')].map(v=>({src:v.currentSrc||v.src||null,blob:(v.currentSrc||v.src||'').startsWith('blob:'),paused:v.paused,currentTime:v.currentTime,duration:v.duration,readyState:v.readyState,videoWidth:v.videoWidth,videoHeight:v.videoHeight})),players:['DPlayer','Hls','jwplayer','videojs','shaka'].filter(k=>!!window[k])})""")
        except Exception as exc: snapshot={"snapshot_error":f"{type(exc).__name__}: {exc}"}
        write_json(session/"player_snapshot.json",snapshot)
        media=[r for r in records if r['type']=="REQUEST" and any(x in (r.get('url','').lower()) for x in ('.m3u8','.mpd','.mp4','.m4s','.ts','.m4v','.cmfv','.cmfa'))]
        manifest.update({"status":"OBSERVATION_COMPLETED","ended_at_utc":now(),"source_url":source.url,"player_url":chosen['url'],"final_player_tab_url":player_page.url,"event_count":len(records),"media_request_count":len(media),"player_snapshot":"player_snapshot.json"})
        write_json(session/"media_request_candidates.json",{"count":len(media),"candidates":media})
        write_json(session/"session_manifest.json",manifest)
        print("\n관찰 결과")
        print(f"이벤트: {len(records)} | 미디어 요청 후보: {len(media)}")
        print(f"결과 폴더: {session}")
        print("새 탭과 Chrome Beta는 자동으로 닫지 않습니다.")
        return 0

if __name__ == '__main__':
    try: raise SystemExit(main())
    except KeyboardInterrupt: print("\n사용자 중단. 저장된 RAW는 보존됩니다."); raise SystemExit(130)
    except Exception as exc: print(f"오류: {type(exc).__name__}: {exc}"); raise SystemExit(1)
