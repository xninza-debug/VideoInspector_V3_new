"""One-pass downloadability diagnosis for VideoInspector V3 V39.

Runs one bounded protection-first diagnosis over the latest analysis session.
No credential values are extracted/replayed; no DRM/key/license bypass is attempted.
"""
from __future__ import annotations
import json, time, traceback
from datetime import datetime, timezone
from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SHARED_PYTHON = PROJECT_ROOT / "04_SHARED" / "python"
if str(SHARED_PYTHON) not in sys.path:
    sys.path.insert(0, str(SHARED_PYTHON))
import download_test as dt

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
MAX_CANDIDATES = 30
ELIGIBLE = {"DIRECT_MP4", "HLS_MANIFEST", "DASH_MANIFEST", "OTHER_VIDEO"}

def _verdict(candidate, protection, result, error=None):
    status = ((result or {}).get("result") or {}).get("status", "")
    drm = protection.get("drm_classification", "")
    encryption = protection.get("encryption", "")
    drm_required = protection.get("drm_required", "")
    if drm in ("DRM_CONFIRMED", "DRM_DECLARATION_CONFIRMED") or drm_required == "CONFIRMED":
        return "DRM_PROTECTED"
    if status == "DOWNLOAD_SUCCESS":
        return "DOWNLOAD_POSSIBLE"
    if status == "DOWNLOADED_VALIDATION_UNCONFIRMED":
        return "CONDITIONALLY_POSSIBLE"
    if status == "DOWNLOAD_BLOCKED":
        return "BLOCKED"
    if status in ("HLS_ENCRYPTED_OR_KEYED_STREAM", "ENCRYPTED_OR_KEYED_STREAM",
                  "DASH_CONTENT_PROTECTION_INDICATED"):
        return "PROTECTED_OR_ENCRYPTED_REVIEW"
    if error or status in ("DOWNLOAD_FAILED", "DOWNLOAD_ERROR"):
        return "INCONCLUSIVE" if not (result or {}).get("result", {}).get("http") else "BLOCKED"
    return "INCONCLUSIVE"

def _separate_tab_evidence(session):
    p = session / "analysis" / "separate_tab_analysis.json"
    if not p.exists():
        return {"report_present": False, "tabs_opened": 0, "playing_observations": 0}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        summary = data.get("summary", {})
        return {
            "report_present": True,
            "video_frame_candidates": summary.get("video_frame_candidates", 0),
            "tabs_opened": summary.get("tabs_opened", 0),
            "playback_observations": summary.get("playback_observations", 0),
            "playing_observations": summary.get("playing_observations", 0),
            "event_counts": data.get("event_counts", {}),
        }
    except Exception as exc:
        return {"report_present": True, "read_error": f"{type(exc).__name__}: {exc}"}

def run():
    started = time.monotonic()
    session_dirs, usable_sessions, skipped, candidates = dt._load_all_session_candidates()
    if not candidates:
        raise RuntimeError("No media candidates found in analysis results.")
    # Keep every unique eligible URL; never treat poster/player assets as video.
    selected = [c for c in candidates if dt.candidate_kind(c) in ELIGIBLE]
    selected = selected[:MAX_CANDIDATES]
    if not selected:
        raise RuntimeError("No eligible direct/HLS/DASH/video candidates found.")
    report = {
        "schema": "VideoInspector V3 one-pass downloadability diagnosis v39",
        "build": "2026-12-07-one-pass-downloadability-diagnostic",
        "started_at": datetime.now(timezone.utc).isoformat(),
        "policy": {
            "one_pass_per_candidate": True, "max_candidates": MAX_CANDIDATES,
            "protection_check_before_transfer": True,
            "credential_values_extracted": False, "credential_values_replayed": False,
            "drm_decryption": False, "license_or_key_retrieval": False,
            "access_control_bypass": False,
        },
        "sessions_scanned": [x.name for x in session_dirs],
        "sessions_with_candidates": [x.name for x in usable_sessions],
        "skipped_sessions": [{"session": n, "reason": r} for n, r in skipped],
        "candidate_count_total": len(candidates),
        "candidate_count_tested": len(selected),
        "candidate_count_deferred": max(0, len([c for c in candidates if dt.candidate_kind(c) in ELIGIBLE]) - len(selected)),
        "items": [],
    }
    for idx, candidate in enumerate(selected, 1):
        kind = dt.candidate_kind(candidate)
        item = {
            "index": idx, "candidate_id": candidate.get("id"),
            "kind": kind, "site": dt.candidate_site_label(candidate),
            "page_title": dt.candidate_title(candidate, idx),
            "page_url": candidate.get("page_url"),
            "media_host": dt.host_from_url(candidate.get("url", "")),
            "media_url": dt._redacted_evidence_url(candidate.get("url", "")),
            "request_context": candidate.get("request_context") or {},
            "protection": {}, "download": {}, "verdict": "INCONCLUSIVE",
        }
        try:
            protection = dt.diagnose_candidate_protection(candidate)
            item["protection"] = protection
            # Confirmed DRM or an explicit license-protection signal is a hard stop.
            if protection.get("drm_classification") == "DRM_CONFIRMED" or protection.get("drm_required") == "CONFIRMED":
                item["download"] = {"result": {"status": "SKIPPED_DRM_PROTECTED",
                                                 "reason": "DRM protection confirmed; no bypass attempted"}}
            else:
                session_name = dt.safe_text(candidate.get("analysis_session"))
                session_dir = RESULTS / session_name if session_name else dt.latest_session_dir()
                result = dt.download_candidate(candidate, session_dir, index=idx)
                item["download"] = result
            item["verdict"] = _verdict(candidate, protection, item["download"])
        except Exception as exc:
            item["error"] = f"{type(exc).__name__}: {exc}"
            item["traceback"] = traceback.format_exc(limit=4)
            item["verdict"] = "INCONCLUSIVE"
            item["download"] = {"result": {"status": "DOWNLOAD_ERROR", "error": item["error"]}}
        report["items"].append(item)
        print(f"[{idx}/{len(selected)}] {item['site']} | {item['page_title']} | {item['kind']} | {item['verdict']}", flush=True)
    # Include separate-player tab/playback evidence from each source session.
    report["separate_player_evidence"] = {
        session.name: _separate_tab_evidence(session) for session in usable_sessions
    }
    counts = {}
    for item in report["items"]:
        counts[item["verdict"]] = counts.get(item["verdict"], 0) + 1
    report["verdict_counts"] = counts
    report["elapsed_seconds"] = round(time.monotonic() - started, 3)
    report["completed_at"] = datetime.now(timezone.utc).isoformat()
    outdir = RESULTS / "_reports"
    outdir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    out = outdir / f"downloadability_diagnosis_v39_{stamp}.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    txt = out.with_suffix(".txt")
    lines = [
        "VideoInspector V3 V39 — ONE-PASS DOWNLOADABILITY DIAGNOSIS",
        f"Candidates tested: {len(selected)} / discovered {len(candidates)}",
        f"Elapsed: {report['elapsed_seconds']} seconds",
        "Verdicts: " + json.dumps(counts, ensure_ascii=False),
        "",
    ]
    for x in report["items"]:
        lines += [f"[{x['verdict']}] {x['site']} | {x['page_title']} | {x['kind']}",
                  f"  Host: {x['media_host']}",
                  f"  Download: {(x.get('download',{}).get('result',{}).get('status') or 'N/A')}",
                  f"  Protection: {(x.get('protection',{}).get('encryption') or 'UNKNOWN')} / DRM={(x.get('protection',{}).get('drm_classification') or 'UNKNOWN')}",
                  f"  Error: {x.get('error') or x.get('download',{}).get('result',{}).get('error') or 'None'}"]
    txt.write_text("\n".join(lines), encoding="utf-8")
    print("\n=== ONE-PASS DIAGNOSIS COMPLETE ===")
    print("JSON:", out)
    print("TXT :", txt)
    print("Verdicts:", json.dumps(counts, ensure_ascii=False))
    return 0 if counts.get("DOWNLOAD_POSSIBLE", 0) else 2

if __name__ == "__main__":
    raise SystemExit(run())
