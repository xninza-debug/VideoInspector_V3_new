"""V56 SmartMerge workspace audit and optional local HLS remux."""
from pathlib import Path
import json
from smart_merge import write_merge_audit, assemble_local_manifest, validate_with_ffmpeg

ROOT=Path(__file__).resolve().parents[2]
DEFAULT=ROOT/"downloads"

def main():
    print("="*68)
    print("VideoInspector V3 - SmartMerge (V56)")
    print("Local workspace audit / manifest-based assembly")
    print("="*68)
    raw=input(f"작업 폴더 경로 (Enter={DEFAULT}): ").strip().strip('"')
    folder=Path(raw) if raw else DEFAULT
    if not folder.exists():
        print(f"[ERROR] 폴더를 찾을 수 없습니다: {folder}")
        input("Enter to close...")
        return 1
    fragments=[p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in {".ts",".m4s",".mp4",".bin",".aac",".m4a"}]
    audit_path,audit=write_merge_audit(folder,fragments)
    print(f"\n조각 검사: {audit['fragment_count']}개 / {audit['total_bytes']:,} bytes")
    print(f"HTML 오류 응답 의심: {audit['html_error_count']}개")
    print(f"미분류: {audit['unknown_count']}개")
    print(f"감사 보고서: {audit_path}")
    manifests=list(folder.rglob("*.m3u8"))
    if not manifests:
        print("\n[INFO] 로컬 HLS manifest가 없어 manifest 순서 기반 병합은 실행하지 않았습니다.")
        input("Enter to close...")
        return 0
    print("\n[LOCAL HLS MANIFEST]")
    for i,p in enumerate(manifests,1): print(f"{i}. {p}")
    choice=input("병합할 manifest 번호 (Enter=취소): ").strip()
    if not choice: return 0
    try: selected=manifests[int(choice)-1]
    except (ValueError,IndexError):
        print("[ERROR] 잘못된 번호입니다."); input("Enter to close..."); return 1
    destination=selected.with_name(selected.stem+"_smartmerge.mp4")
    result=assemble_local_manifest(selected,destination)
    print("\n[SMARTMERGE RESULT]")
    print(json.dumps(result,ensure_ascii=False,indent=2))
    input("Enter to close...")
    return 0 if result.get("status") in {"SUCCESS","SKIPPED","BLOCKED"} else 1

if __name__=="__main__":
    raise SystemExit(main())
