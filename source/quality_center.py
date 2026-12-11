'''V38 evidence-based quality center'''
from __future__ import annotations
import argparse, json
from collections import Counter
from datetime import datetime
from html import escape
from pathlib import Path

def _load(path):
    try: return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc: return {"_load_error": f"{type(exc).__name__}: {exc}"}

def build_quality_report(analysis_dir: Path, downloads_root: Path | None = None):
    analysis_dir=Path(analysis_dir)
    summary=_load(analysis_dir/"summary.json"); media=_load(analysis_dir/"media_analysis.json")
    audit=_load(analysis_dir/"collection_audit.json"); status=_load(analysis_dir/"analysis_status.json")
    items=media.get("items",[]) if isinstance(media,dict) else []
    checks=[]; findings=[]
    def check(name, passed, detail, severity="INFO", status_override=None):
        status = status_override or ("PASS" if passed else "REVIEW")
        checks.append({"check":name,"status":status,"severity":severity,"detail":detail})
        if status in ("FAIL", "REVIEW"):
            findings.append({"severity":severity,"title":name,"detail":detail})
    check("분석 산출물 읽기",not any(x.get("_load_error") for x in (summary,media,audit,status)),"summary/media/audit/status JSON 파싱")
    check("원본 이벤트 수 확인",isinstance(summary.get("event_count"),int),f"event_count={summary.get('event_count')!r}","HIGH")
    check("미디어 후보 목록 확인",isinstance(items,list) and bool(items),
          f"candidate_count={len(items) if isinstance(items,list) else 'invalid'}; 빈 목록은 수집 성공으로 간주하지 않음",
          "HIGH", None if items else "REVIEW")
    ids=[str(x.get("request_id")) for x in items if x.get("request_id") is not None]
    dup=len(ids)-len(set(ids))
    check("후보 request_id 중복",dup==0,f"중복={dup}","MEDIUM")
    missing=sum(not x.get("url") for x in items)
    check("후보 URL 누락",missing==0,f"누락={missing}","HIGH")
    noctx=sum(not (x.get("page_url_at_event") or x.get("page_url") or x.get("page_id")) for x in items)
    check("이벤트 시점 페이지 연결",noctx==0,f"컨텍스트 미확인={noctx}","MEDIUM")
    cats=Counter(str(x.get("category") or "UNKNOWN") for x in items)
    prot=Counter(str(((x.get("protection") or {}).get("protection_discovery_status")) or "NOT_ATTACHED") for x in items)
    check("AES-128과 DRM 별도 판정",True,"저장된 보호 결과를 별도 집계. 라이선스/키 데이터는 검사하거나 추출하지 않음","HIGH")
    quality=audit.get("collection_quality","UNKNOWN") if isinstance(audit,dict) else "UNKNOWN"
    check("수집 감사 상태",quality not in ("UNKNOWN",None),f"collection_quality={quality}","MEDIUM")
    check("다운로드 성공 판정 기준","downloadability" in json.dumps(media,ensure_ascii=False),
          "미디어 분석에 다운로드성 판정 필드 존재 여부","MEDIUM")
    separate_path=analysis_dir/"separate_tab_analysis.json"
    separate=_load(separate_path) if separate_path.exists() else {}
    check("독립 탭 분석 보고서",separate_path.exists(),"separate_tab_analysis.json 생성 여부","MEDIUM")
    if separate_path.exists():
        separate_summary=separate.get("summary",{})
        frame_candidates=int(separate_summary.get("video_frame_candidates") or 0)
        opened_count=int(separate_summary.get("tabs_opened") or 0)
        playback_count=int(separate_summary.get("playback_observations") or 0)
        playing_count=int(separate_summary.get("playing_observations") or 0)
        event_counts=separate.get("event_counts") or {}
        scan_failures=sum(int(v or 0) for k,v in event_counts.items() if "SCAN_FAILED" in str(k))
        scan_status = "FAIL" if scan_failures else ("REVIEW" if frame_candidates == 0 else "PASS")
        check("독립 탭 프레임 스캔", scan_failures == 0 and frame_candidates > 0,
              f"영상 프레임 후보={frame_candidates}, 스캔 실패={scan_failures}",
              "HIGH", scan_status)
        strategy_rows = separate.get("execution_strategy_diagnostics", [])
        fallback_requested = any(x.get("strategy") == "SEPARATE_TAB_FALLBACK" for x in strategy_rows)
        if fallback_requested:
            launch_status = "PASS" if opened_count > 0 else "FAIL"
        else:
            launch_status = "NOT_APPLICABLE" if frame_candidates else "REVIEW"
        check("적응형 별도 탭 전환", opened_count > 0 or not fallback_requested,
              f"영상 프레임 후보={frame_candidates}, fallback 요청={fallback_requested}, 별도 탭 열림={opened_count}",
              "HIGH", launch_status)
        if opened_count > 0:
            playback_status = "PASS" if playback_count > 0 and playing_count > 0 else (
                "FAIL" if playback_count > 0 and playing_count == 0 else "REVIEW")
        else:
            playback_status = "NOT_APPLICABLE" if not fallback_requested else "FAIL"
        check("별도 탭 실제 재생 진행 확인", playback_status == "PASS",
              f"열린 탭={opened_count}, 재생 관찰={playback_count}, currentTime 진행 확인={playing_count}",
              "HIGH", playback_status)
        episode_rows=separate.get("episode_link_candidates",[])
        confirmed=sum(1 for x in episode_rows if x.get("episode_identity_confirmed"))
        if episode_rows:
            check("회차 정체성 검증",confirmed > 0, f"회차 후보={len(episode_rows)}, 확정={confirmed}; 후보 발견은 회차 확인과 다름","MEDIUM")
    reports=[]
    download_results=[]
    if downloads_root and Path(downloads_root).exists():
        for f in Path(downloads_root).rglob("*.json"):
            if "_reports" in f.parts and any(k in f.name.lower() for k in ("download","protection")):
                reports.append(str(f))
        session_name = analysis_dir.parent.name
        for f in Path(downloads_root).rglob("download_result.json"):
            if session_name not in f.parts:
                continue
            item=_load(f)
            if isinstance(item,dict) and not item.get("_load_error"):
                item["_report_path"]=str(f)
                download_results.append(item)
    browser_cookie_observed=sum(1 for x in items if (x.get("request_context") or {}).get("cookie_present"))
    context_rows=[]
    for x in items:
        rc=x.get("request_context") or {}
        if rc:
            context_rows.append({"request_id":x.get("request_id"),"url":x.get("url"),
                "page_url":x.get("page_url_at_event"),"cookie_present":rc.get("cookie_present"),
                "cookie_count":rc.get("cookie_count"),"cookie_names":rc.get("cookie_names",[]),
                "authorization_present":rc.get("authorization_present"),
                "referer_present":rc.get("referer_present"),"referer":rc.get("referer"),
                "origin_present":rc.get("origin_present"),"user_agent":rc.get("user_agent"),
                "range":rc.get("range"),"cookie_fingerprint_session_scoped":rc.get("cookie_fingerprint_session_scoped")})
    (analysis_dir/"request_context_audit.json").write_text(json.dumps({
        "schema":"VideoInspector V3 request context audit v38","candidate_count":len(context_rows),
        "browser_cookie_observed_candidates":browser_cookie_observed,
        "credential_values_persisted":False,"items":context_rows,
        "note":"쿠키 값/Authorization 값은 저장하지 않음. 쿠키 이름, 존재 여부, 세션 범위 지문 및 Referer/Origin 등의 요청 맥락만 기록."},ensure_ascii=False,indent=2),encoding="utf-8")
    failures=[]
    for row in download_results:
        res=row.get("result") or {}
        if res.get("status") not in ("DOWNLOAD_SUCCESS",):
            failures.append({"path":row.get("_report_path"),"status":res.get("status"),
                "http":res.get("http"),"bytes":res.get("bytes",0),"error":res.get("error"),
                "diagnosis":res.get("diagnosis"),"possible_context_causes":res.get("possible_context_causes"),
                "segments_total":res.get("segments_total"),"segments_downloaded":res.get("segments_downloaded"),
                "request_context_comparison":row.get("request_context_comparison"),
                "request_context_diagnostics":row.get("request_context_diagnostics")})
    check("브라우저 요청 맥락 기록",bool(context_rows),f"맥락 정보가 연결된 후보={len(context_rows)}, Cookie 관측 후보={browser_cookie_observed}","HIGH",
          None if context_rows else "REVIEW")
    check("다운로드 결과 역추적",bool(download_results),f"다운로드 결과 파일={len(download_results)}, 실패/미확인={len(failures)}","HIGH",
          None if download_results else "REVIEW")
    if download_results:
        wrong_versions=[x.get("schema") for x in download_results
                        if not any(v in str(x.get("schema", "")).lower() for v in ("v38", "v40", "v42", "v43"))]
        check("다운로드 모듈 결과 버전 일치",not wrong_versions,f"허용된 다운로드 모듈 버전(V38/V40/V42/V43) 이외 결과 스키마={wrong_versions[:8]}","HIGH",
              None if not wrong_versions else "FAIL")
    if failures:
        findings.append({"severity":"HIGH","title":"다운로드 실패 또는 미검증 항목","detail":f"실패/미검증 {len(failures)}건. HTTP 상태, 브라우저 요청 맥락 차이, 수신 바이트 및 세그먼트 수를 함께 확인해야 함."})
    if not items: findings.append({"severity":"HIGH","title":"분석 후보 없음","detail":"수집 누락인지 실제 미디어 부재인지 원본 JSONL 확인 필요"})
    if noctx: findings.append({"severity":"MEDIUM","title":"페이지 컨텍스트 보완","detail":"원본 이벤트에서 page_url/page_id 역추적 필요"})
    if quality in ("UNKNOWN",None): findings.append({"severity":"HIGH","title":"수집 품질 미확정","detail":"수집 감사 결과가 없거나 판정 불가"})
    session_name = analysis_dir.parent.name
    batch_summaries=[]
    if downloads_root and Path(downloads_root).exists():
        for batch_file in (Path(downloads_root)/"_batches").glob("download_batch_*.json"):
            batch=_load(batch_file)
            if isinstance(batch,dict) and session_name in batch.get("sessions_scanned",[]):
                batch_summaries.append({"path":str(batch_file),"batch_number":batch.get("batch_number"),
                    "candidate_count":batch.get("candidate_count",0),
                    "excluded_by_user_count":batch.get("excluded_by_user_count",0),
                    "success_count":batch.get("success_count",0),
                    "other_or_failed_count":batch.get("other_or_failed_count",0),
                    "items":batch.get("items",[])})
    batch_items=[item for batch in batch_summaries for item in batch.get("items",[])]
    batch_status_counts=Counter(str(item.get("status") or "UNKNOWN") for item in batch_items)
    check("다운로드 메뉴 처리 결과 연결",True,
          f"배치 요약={len(batch_summaries)}, 상태 분포={dict(batch_status_counts)}; SKIPPED_BY_USER는 사용자 의도 제외로 실패 집계하지 않음",
          "MEDIUM")
    payload={"schema":"VideoInspector V3 V43 quality report","generated_at":datetime.now().astimezone().isoformat(),
      "analysis_dir":str(analysis_dir),"summary":{"events":summary.get("event_count"),"media_candidates":len(items),
      "category_counts":dict(cats),"protection_counts":dict(prot),"check_count":len(checks),
      "review_count":sum(x["status"]=="REVIEW" for x in checks),"finding_count":len(findings),"download_report_count":len(reports),
      "download_result_count":len(download_results),"download_failure_count":len(failures),"browser_cookie_observed_candidates":browser_cookie_observed,
      "download_batch_count":len(batch_summaries),"download_batch_status_counts":dict(batch_status_counts)},
      "checks":checks,"findings":findings,"download_report_files":reports,
      "download_failure_analysis":failures,"download_batch_summaries":batch_summaries,
      "download_batch_status_counts":dict(batch_status_counts),"request_context_audit_file":"request_context_audit.json",
      "limitations":["정적 산출물 내부 점검이며 실제 사이트/브라우저 작동 보증이 아님",
      "응답 상태·Content-Length·매니페스트 관측은 파일 무결성 또는 재생 성공의 증명이 아님",
      "서비스 약관 및 권리자의 다운로드 허용 여부는 네트워크 관찰만으로 판정하지 않음"]}
    (analysis_dir/"quality_report.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    def page(title,body):
        style="<style>body{font-family:Arial,sans-serif;max-width:1400px;margin:28px auto;padding:0 18px;line-height:1.5}nav a{margin-right:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #bbb;padding:8px;text-align:left;vertical-align:top}.review{color:#9a5700}.pass{color:#16723b}.card{display:inline-block;padding:12px;margin:5px;border:1px solid #bbb;min-width:140px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f5f5;padding:12px}</style>"
        nav='<nav><a href="quality_dashboard.html">전체 현황</a><a href="quality_verification.html">기능 검증</a><a href="quality_improvements.html">보완 과제</a><a href="separate_tab_analysis.html">독립 탭/회차 분석</a><a href="request_context_audit.html">요청 맥락 진단</a><a href="download_failure_analysis.html">다운로드 실패 분석</a><a href="report.html">기존 분석</a></nav>'
        return '<!doctype html><html lang="ko"><meta charset="utf-8">'+style+'<body>'+nav+'<h1>'+escape(title)+'</h1>'+body+'</body></html>'
    s=payload["summary"]
    cards="".join('<div class="card"><b>'+escape(str(k))+'</b><br>'+escape(str(v))+'</div>' for k,v in
      [("이벤트",s["events"]),("미디어 후보",s["media_candidates"]),("검증 항목",s["check_count"]),("검토 필요",s["review_count"]),("보완 과제",s["finding_count"])])
    cats="<pre>"+escape(json.dumps({"category":s["category_counts"],"protection":s["protection_counts"]},ensure_ascii=False,indent=2))+"</pre>"
    limits="<ul>"+"".join("<li>"+escape(x)+"</li>" for x in payload["limitations"])+"</ul>"
    rows="".join("<tr><td>"+escape(c["check"])+"</td><td class='"+c["status"].lower()+"'>"+c["status"]+"</td><td>"+escape(c["severity"])+"</td><td>"+escape(c["detail"])+"</td></tr>" for c in checks)
    frows="".join("<tr><td>"+escape(f["severity"])+"</td><td>"+escape(f["title"])+"</td><td>"+escape(f["detail"])+"</td></tr>" for f in findings) or "<tr><td colspan='3'>자동 점검에서 발견된 보완 항목 없음</td></tr>"
    batch_html="<h2>다운로드 배치 처리 현황</h2><p>사용자 제외(SKIPPED_BY_USER)는 실패가 아닌 의도적 제외로 분리합니다.</p><pre>"+escape(json.dumps({"batches":batch_summaries,"status_counts":dict(batch_status_counts)},ensure_ascii=False,indent=2))+"</pre>"
    (analysis_dir/"quality_dashboard.html").write_text(page("V43 전체 현황",cards+"<h2>분석 분포</h2>"+cats+batch_html+"<h2>해석상 제한</h2>"+limits),encoding="utf-8")
    (analysis_dir/"quality_verification.html").write_text(page("V43 기능 검증","<p>저장 결과 정합성 검사이며 라이브 테스트와 구분됩니다.</p><table><tr><th>검증 항목</th><th>상태</th><th>심각도</th><th>근거</th></tr>"+rows+"</table>"),encoding="utf-8")
    context_rows_html="".join("<tr><td>"+escape(str(x.get("request_id")))+"</td><td>"+escape(str(x.get("url")))+"</td><td>"+escape(str(x.get("cookie_present")))+"</td><td>"+escape(", ".join(x.get("cookie_names",[])))+"</td><td>"+escape(str(x.get("authorization_present")))+"</td><td>"+escape(str(x.get("referer")))+"</td><td>"+escape(str(x.get("origin_present")))+"</td><td>"+escape(str(x.get("user_agent")))+"</td></tr>" for x in context_rows)
    (analysis_dir/"request_context_audit.html").write_text(page("브라우저 요청 맥락 진단","<p>쿠키/인증 값은 저장하지 않고, 실제 브라우저 요청에서 관측된 존재 여부와 이름 및 Referer/Origin/User-Agent 정보를 비교합니다.</p><table><tr><th>Request</th><th>URL</th><th>Cookie</th><th>Cookie names</th><th>Authorization</th><th>Referer</th><th>Origin</th><th>User-Agent</th></tr>"+context_rows_html+"</table>"),encoding="utf-8")
    failure_html="<pre>"+escape(json.dumps(failures,ensure_ascii=False,indent=2)) + "</pre>"
    (analysis_dir/"download_failure_analysis.html").write_text(page("다운로드 실패 원인 분석",failure_html),encoding="utf-8")
    (analysis_dir/"quality_improvements.html").write_text(page("V38 보완 과제","<table><tr><th>심각도</th><th>항목</th><th>상세</th></tr>"+frows+"</table><h2>제한 사항</h2>"+limits),encoding="utf-8")
    return payload

def main():
    p=argparse.ArgumentParser(); p.add_argument("analysis_dir",type=Path); p.add_argument("--downloads-root",type=Path)
    a=p.parse_args(); r=build_quality_report(a.analysis_dir,a.downloads_root)
    print(f"V38 품질 보고서: {a.analysis_dir} | 검증 {r['summary']['check_count']} | 검토 {r['summary']['review_count']}")
    return 0
if __name__=="__main__": raise SystemExit(main())
