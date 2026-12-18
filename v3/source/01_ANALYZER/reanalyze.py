from __future__ import annotations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ANALYZER = Path(__file__).resolve().parent
sys.path.insert(0, str(ANALYZER))
from analyze_results import analyze

RESULTS = ROOT / "results"

def main():
    sessions = sorted((p for p in RESULTS.glob("analysis_*") if p.is_dir() and
                       any(p.rglob("events_*.jsonl"))), key=lambda p: p.stat().st_mtime, reverse=True)
    if not sessions:
        print("재분석할 RAW 세션이 없습니다."); input("Enter: "); return 1
    print("RAW가 보존된 세션 - 분석 재실행")
    for i, p in enumerate(sessions, 1):
        status_path = p / "analysis_run_status.json"
        status = ""
        if status_path.exists():
            try: status = json.loads(status_path.read_text(encoding="utf-8")).get("status", "")
            except Exception: status = "상태 파일 오류"
        print(f"{i}. {p.name} {status}")
    raw = input("번호 (0=취소): ").strip()
    if raw == "0": return 0
    if not raw.isdigit() or not 1 <= int(raw) <= len(sessions):
        print("잘못된 번호입니다."); input("Enter: "); return 2
    session = sessions[int(raw)-1]
    print(f"재분석 시작: {session.name}")
    try:
        out, summary = analyze(session)
        (session / "analysis_run_status.json").write_text(json.dumps({
            "status": "COMPLETED", "analysis_directory": str(out),
            "event_count": summary.get("event_count")
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"분석 완료: {out}")
    except KeyboardInterrupt:
        (session / "analysis_run_status.json").write_text(json.dumps({
            "status": "INTERRUPTED_RAW_PRESERVED_ANALYSIS_INCOMPLETE",
            "reason": "CTRL_C_DURING_REANALYSIS"
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        print("분석만 중단되었습니다. RAW는 변경하지 않았습니다.")
        return 130
    except Exception as exc:
        (session / "analysis_run_status.json").write_text(json.dumps({
            "status": "FAILED", "error_type": type(exc).__name__, "error": str(exc)
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"분석 실패: {type(exc).__name__}: {exc}")
        return 1
    input("Enter를 누르면 종료합니다.")
    return 0

if __name__ == "__main__": raise SystemExit(main())
