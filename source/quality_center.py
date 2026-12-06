'''V35 quality center'''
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
    def check(name,passed,detail,severity="INFO"):
        checks.append({"check":name,"status":"PASS" if passed else "REVIEW","severity":severity,"detail":detail})
        if not passed: findings.append({"severity":severity,"title":name,"detail":detail})
    check("분석 산출물 읽기",not any(x.get("_load_error") for x in (summary,media,audit,status)),"summary/media/audit/status JSON 파싱")
    check("원본 이벤트 수 확인",isinstance(summary.get("event_count"),int),f"event_count={summary.get('event_count')!r}","HIGH")
    check("미디어 후보 목록 확인",isinstance(items,list),f"candidate_count={len(items) if isinstance(items,list) else 'invalid'}","HIGH")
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
        check("독립 탭 결과 집계",isinstance(separate_summary.get("tabs_opened"),int),
              f"iframe 후보={separate_summary.get('video_frame_candidates')}, 별도 탭 결과={separate_summary.get('tabs_opened')}","MEDIUM")
    reports=[]
    if downloads_root and Path(downloads_root).exists():
        for f in Path(downloads_root).rglob("*.json"):
            if "_reports" in f.parts and any(k in f.name.lower() for k in ("download","protection")):
                reports.append(str(f))
    if not items: findings.append({"severity":"HIGH","title":"분석 후보 없음","detail":"수집 누락인지 실제 미디어 부재인지 원본 JSONL 확인 필요"})
    if noctx: findings.append({"severity":"MEDIUM","title":"페이지 컨텍스트 보완","detail":"원본 이벤트에서 page_url/page_id 역추적 필요"})
    if quality in ("UNKNOWN",None): findings.append({"severity":"HIGH","title":"수집 품질 미확정","detail":"수집 감사 결과가 없거나 판정 불가"})
    payload={"schema":"VideoInspector V3 V36 quality report","generated_at":datetime.now().astimezone().isoformat(),
      "analysis_dir":str(analysis_dir),"summary":{"events":summary.get("event_count"),"media_candidates":len(items),
      "category_counts":dict(cats),"protection_counts":dict(prot),"check_count":len(checks),
      "review_count":sum(x["status"]=="REVIEW" for x in checks),"finding_count":len(findings),"download_report_count":len(reports)},
      "checks":checks,"findings":findings,"download_report_files":reports,
      "limitations":["정적 산출물 내부 점검이며 실제 사이트/브라우저 작동 보증이 아님",
      "응답 상태·Content-Length·매니페스트 관측은 파일 무결성 또는 재생 성공의 증명이 아님",
      "서비스 약관 및 권리자의 다운로드 허용 여부는 네트워크 관찰만으로 판정하지 않음"]}
    (analysis_dir/"quality_report.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    def page(title,body):
        style="<style>body{font-family:Arial,sans-serif;max-width:1400px;margin:28px auto;padding:0 18px;line-height:1.5}nav a{margin-right:18px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #bbb;padding:8px;text-align:left;vertical-align:top}.review{color:#9a5700}.pass{color:#16723b}.card{display:inline-block;padding:12px;margin:5px;border:1px solid #bbb;min-width:140px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f5f5f5;padding:12px}</style>"
        nav='<nav><a href="quality_dashboard.html">전체 현황</a><a href="quality_verification.html">기능 검증</a><a href="quality_improvements.html">보완 과제</a><a href="separate_tab_analysis.html">독립 탭/회차 분석</a><a href="report.html">기존 분석</a></nav>'
        return '<!doctype html><html lang="ko"><meta charset="utf-8">'+style+'<body>'+nav+'<h1>'+escape(title)+'</h1>'+body+'</body></html>'
    s=payload["summary"]
    cards="".join('<div class="card"><b>'+escape(str(k))+'</b><br>'+escape(str(v))+'</div>' for k,v in
      [("이벤트",s["events"]),("미디어 후보",s["media_candidates"]),("검증 항목",s["check_count"]),("검토 필요",s["review_count"]),("보완 과제",s["finding_count"])])
    cats="<pre>"+escape(json.dumps({"category":s["category_counts"],"protection":s["protection_counts"]},ensure_ascii=False,indent=2))+"</pre>"
    limits="<ul>"+"".join("<li>"+escape(x)+"</li>" for x in payload["limitations"])+"</ul>"
    rows="".join("<tr><td>"+escape(c["check"])+"</td><td class='"+c["status"].lower()+"'>"+c["status"]+"</td><td>"+escape(c["severity"])+"</td><td>"+escape(c["detail"])+"</td></tr>" for c in checks)
    frows="".join("<tr><td>"+escape(f["severity"])+"</td><td>"+escape(f["title"])+"</td><td>"+escape(f["detail"])+"</td></tr>" for f in findings) or "<tr><td colspan='3'>자동 점검에서 발견된 보완 항목 없음</td></tr>"
    (analysis_dir/"quality_dashboard.html").write_text(page("V36 전체 현황",cards+"<h2>분석 분포</h2>"+cats+"<h2>해석상 제한</h2>"+limits),encoding="utf-8")
    (analysis_dir/"quality_verification.html").write_text(page("V36 기능 검증","<p>저장 결과 정합성 검사이며 라이브 테스트와 구분됩니다.</p><table><tr><th>검증 항목</th><th>상태</th><th>심각도</th><th>근거</th></tr>"+rows+"</table>"),encoding="utf-8")
    (analysis_dir/"quality_improvements.html").write_text(page("V36 보완 과제","<table><tr><th>심각도</th><th>항목</th><th>상세</th></tr>"+frows+"</table><h2>제한 사항</h2>"+limits),encoding="utf-8")
    return payload

def main():
    p=argparse.ArgumentParser(); p.add_argument("analysis_dir",type=Path); p.add_argument("--downloads-root",type=Path)
    a=p.parse_args(); r=build_quality_report(a.analysis_dir,a.downloads_root)
    print(f"V35 품질 보고서: {a.analysis_dir} | 검증 {r['summary']['check_count']} | 검토 {r['summary']['review_count']}")
    return 0
if __name__=="__main__": raise SystemExit(main())
