from __future__ import annotations
import json, re
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
DOWNLOADS = ROOT / "downloads"
ALIASES = {"TVMON": ("tvmon",), "MVKING": ("mvking",), "MIMITV": ("mimitv",), "COKCOKTV": ("cokcok",), "AV19": ("av19",)}
MEDIA_EXT = (".m3u8", ".mpd", ".mp4", ".ts", ".m4s", ".cmfv", ".cmfa", ".webm")

def site_of(url):
    try: host = (urlsplit(str(url or "")).hostname or "").lower()
    except Exception: return None
    for site, aliases in ALIASES.items():
        if any(a in host for a in aliases): return site
    return None

def safe_url(url):
    try:
        p = urlsplit(str(url or ""))
        if not p.scheme or not p.netloc: return ""
        return urlunsplit((p.scheme, p.netloc, p.path, "[query-redacted]" if p.query else "", ""))
    except Exception: return ""

def walk_dicts(obj):
    if isinstance(obj, dict):
        yield obj
        for v in obj.values(): yield from walk_dicts(v)
    elif isinstance(obj, list):
        for v in obj: yield from walk_dicts(v)

def load_events(session):
    events=[]
    for path in session.rglob("events_*.jsonl"):
        try:
            with path.open("r", encoding="utf-8") as f:
                for line in f:
                    try: events.append(json.loads(line))
                    except json.JSONDecodeError: continue
        except OSError: pass
    return events

def request_context_summary(ctx):
    ctx = ctx if isinstance(ctx, dict) else {}
    names = ["referer", "referrer", "origin", "user_agent", "accept", "range"]
    return {k: bool(ctx.get(k)) for k in names} | {
        "cookie_present": bool(ctx.get("cookie_present") or ctx.get("cookie") or ctx.get("cookie_names")),
        "cookie_names": sorted(set(ctx.get("cookie_names") or [])),
        "authorization_present": bool(ctx.get("authorization_present") or ctx.get("authorization")),
    }

def inspect_session(session):
    events = load_events(session)
    counts = {}; target_ids=set(); frame_ids=set(); player_ids=set(); media=[]; player_events=[]; request_events=[]
    for ev in events:
        typ = str(ev.get("event_type") or ev.get("type") or "UNKNOWN"); counts[typ]=counts.get(typ,0)+1
        d = ev.get("data") if isinstance(ev.get("data"), dict) else ev
        url = d.get("url") or d.get("page_url_at_event") or d.get("page_url") or d.get("frame_url")
        site = site_of(url) or site_of(d.get("frame_url"))
        if not site: continue
        for key, bucket in (("target_id",target_ids),("targetId",target_ids),("frame_id",frame_ids),("frameId",frame_ids),("player_id",player_ids)):
            if d.get(key): bucket.add(str(d[key]))
        if typ.startswith("PLAYER") or "PLAYER" in typ: player_events.append({"type":typ,"url":safe_url(url),"player_id":d.get("player_id") or d.get("id"),"frame_url":safe_url(d.get("frame_url"))})
        if "NETWORK" in typ or "REQUEST" in typ or "RESPONSE" in typ:
            request_events.append({"type":typ,"url":safe_url(d.get("request_url") or d.get("url")),"http":d.get("status") or d.get("status_code"),"mime":d.get("mime") or d.get("mime_type") or d.get("content_type"),"page_url":safe_url(d.get("page_url_at_event") or d.get("page_url")),"frame_url":safe_url(d.get("frame_url")),"target_id":d.get("target_id") or d.get("targetId")})
            u=str(d.get("request_url") or d.get("url") or "").lower().split("?",1)[0]
            mime=str(d.get("mime") or d.get("mime_type") or d.get("content_type") or "").lower()
            if u.endswith(MEDIA_EXT) or any(x in mime for x in ("mpegurl","dash+xml","video/","iso.segment")):
                media.append({"url":safe_url(u),"mime":mime,"http":d.get("status") or d.get("status_code"),"page_url":safe_url(d.get("page_url_at_event") or d.get("page_url")),"frame_url":safe_url(d.get("frame_url")),"target_id":d.get("target_id") or d.get("targetId")})
    # Count target/frame/player/media links only when a shared explicit identifier exists.
    edges=[]
    for m in media:
        edges.append({"media":m["url"],"page_url":m["page_url"],"frame_url":m["frame_url"],"target_id":m["target_id"],"link_strength":"OBSERVED_SHARED_FIELDS" if (m["frame_url"] or m["target_id"] or m["page_url"]) else "URL_ONLY"})
    report={"schema":"VideoInspector V3 site diagnostics v1","session":session.name,"created_at_utc":datetime.now(timezone.utc).isoformat(),
            "event_count":len(events),"event_type_counts":counts,"sites":{}}
    for site in ALIASES:
        site_events=[]
        for ev in events:
            d=ev.get("data") if isinstance(ev.get("data"),dict) else ev
            if site_of(d.get("page_url_at_event") or d.get("page_url") or d.get("url") or d.get("frame_url"))==site: site_events.append(ev)
        if not site_events: continue
        site_media=[m for m in media if site_of(m.get("page_url") or m.get("frame_url"))==site]
        site_players=[p for p in player_events if site_of(p.get("url") or p.get("frame_url"))==site]
        site_target_ids=set(); site_frame_ids=set(); site_player_ids=set()
        for ev in site_events:
            d=ev.get("data") if isinstance(ev.get("data"),dict) else ev
            for key,bucket in (("target_id",site_target_ids),("targetId",site_target_ids),("frame_id",site_frame_ids),("frameId",site_frame_ids),("player_id",site_player_ids)):
                if d.get(key): bucket.add(str(d[key]))
        report["sites"][site]={"event_count":len(site_events),"player_observation_count":len(site_players),"media_request_count":len(site_media),"target_ids":sorted(site_target_ids),"frame_ids":sorted(site_frame_ids),"player_ids":sorted(site_player_ids),"media_evidence":site_media[:100],"player_evidence":site_players[:100],
            "player_to_media_status":"MEDIA_OBSERVED_REQUIRES_RELATION_CHECK" if site_media and site_players else ("PLAYER_FOUND_MEDIA_NOT_CAPTURED" if site_players else "NO_PLAYER_EVIDENCE"),
            "interpretation":"이 결과는 현재 RAW에서 관찰된 연결 증거만 표시하며, 페이지/프레임/플레이어의 동일성을 추정하지 않습니다."}
    report["mvking_403_diagnosis"]=find_403_reports(session)
    report["tvmon_media_path_diagnosis"]={"purpose":"Target → Frame → Player → Media 증거를 RAW에서 확인", "result":report["sites"].get("TVMON",{}).get("player_to_media_status","NO_TVMON_EVIDENCE"), "next_missing_evidence": ["Player와 Frame의 공통 frame/target/page 식별자", "동일 페이지 재생 시점의 HLS/DASH/MP4/TS 응답", "요청-응답 상태와 MIME"]}
    return report

def find_403_reports(session):
    roots=[session,DOWNLOADS]
    found=[]; seen=set()
    for root in roots:
        if not root.exists(): continue
        for p in root.rglob("download_result.json"):
            try: data=json.loads(p.read_text(encoding="utf-8"))
            except Exception: continue
            result=data.get("result") if isinstance(data.get("result"),dict) else {}
            candidate=data.get("candidate") if isinstance(data.get("candidate"),dict) else {}
            http=result.get("http") or data.get("http") or data.get("status_code")
            if str(http)!="403":
                for obj in walk_dicts(data):
                    if str(obj.get("http") or obj.get("status_code"))=="403": http=403; break
            url=candidate.get("url") or data.get("url") or data.get("request_url")
            site=site_of(candidate.get("page_url") or data.get("page_url") or url)
            if str(http)!="403" or site!="MVKING": continue
            key=(str(p),safe_url(url))
            if key in seen: continue
            seen.add(key)
            ctx=candidate.get("request_context") or data.get("request_context") or {}
            req=data.get("request") if isinstance(data.get("request"),dict) else {}
            headers=req.get("headers") if isinstance(req.get("headers"),dict) else {}
            found.append({"report":str(p),"media_url":safe_url(url),"request_context":request_context_summary(ctx),"downloader_headers_present":{"referer":bool(headers.get("Referer") or headers.get("referer")),"origin":bool(headers.get("Origin") or headers.get("origin")),"user_agent":bool(headers.get("User-Agent") or headers.get("user-agent")),"cookie":bool(headers.get("Cookie") or headers.get("cookie")),"authorization":bool(headers.get("Authorization") or headers.get("authorization"))},"diagnostic":"HTTP_403_ACCESS_DENIED_OR_SESSION_CONTEXT_MISMATCH","safe_next_checks":["브라우저에서 동일 세션으로 해당 매니페스트가 정상 응답하는지 확인","관찰된 Referer/Origin/User-Agent의 존재 여부 비교","브라우저 요청과 다운로더 요청의 Cookie/Authorization 존재 여부만 비교(값은 저장·재전송하지 않음)","403 응답의 서버/CDN 응답 헤더와 시간 기록 비교"],"not_attempted":["인증 우회","토큰 추측·재생","DRM/키 우회"]})
    return found

def main():
    sessions=sorted((p for p in RESULTS.glob("analysis_*") if p.is_dir()),key=lambda p:p.stat().st_mtime,reverse=True)
    if not sessions: print("분석 세션이 없습니다."); return 1
    print("진단할 세션 선택")
    for i,s in enumerate(sessions,1): print(f"{i}. {s.name}")
    raw=input("번호 (0=취소): ").strip()
    if raw=="0": return 0
    if not raw.isdigit() or not 1<=int(raw)<=len(sessions): return 2
    session=sessions[int(raw)-1]; report=inspect_session(session)
    out=session/"analysis"/"site_diagnostics.json"; out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"진단 저장: {out}")
    for site,item in report["sites"].items(): print(f"{site}: players={item['player_observation_count']} media={item['media_request_count']} -> {item['player_to_media_status']}")
    print(f"MVKing 403 evidence: {len(report['mvking_403_diagnosis'])}건")
    input("Enter를 누르면 종료합니다."); return 0

if __name__=="__main__": raise SystemExit(main())
