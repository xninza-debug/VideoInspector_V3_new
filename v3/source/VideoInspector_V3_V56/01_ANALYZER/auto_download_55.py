# -*- coding: utf-8 -*-
"""Menu 55: analyze the current CDP browser session, then download one best eligible candidate.

The analyzer remains the source of truth for RAW capture. This coordinator only
uses the newly-created analysis session and the existing conservative downloader.
No credential replay, DRM/license bypass, or key substitution is performed.
"""
from __future__ import annotations

import json
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANALYZER = ROOT / "01_ANALYZER"
DOWNLOADER = ROOT / "02_DOWNLOADER"
for item in (ANALYZER, DOWNLOADER, ROOT / "04_SHARED" / "python"):
    if str(item) not in sys.path:
        sys.path.insert(0, str(item))


def _write_report(session: Path, payload: dict) -> Path:
    out = session / "analysis" / "menu55_auto_download.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def main() -> int:
    print("=" * 72)
    print("VIDEOINSPECTOR V3 - MENU 55 INTEGRATED ANALYSIS / AUTO DOWNLOAD")
    print("=" * 72)
    print("[1/4] Current Chrome Beta CDP tab will be analyzed.")
    print("[INFO] Analyzer records until Enter. For a fresh capture, press Ctrl+R in Chrome now.")

    import main as analyzer_main
    import download_test as downloader

    before = set(p.resolve() for p in (ROOT / "results").glob("analysis_*") if p.is_dir())
    analyzer_rc = analyzer_main.main()
    if analyzer_rc != 0:
        print(f"[STOP] Analysis ended with code {analyzer_rc}; no automatic download started.")
        return analyzer_rc

    created = [p for p in (ROOT / "results").glob("analysis_*") if p.is_dir() and p.resolve() not in before]
    if not created:
        print("[BLOCKED] No new analysis session was created.")
        return 2
    session = max(created, key=lambda p: p.stat().st_mtime)
    analysis_file, data = downloader.load_analysis(session)
    candidates = downloader.collect_candidates(data)
    candidates = [c for c in candidates if downloader.candidate_kind(c) in {
        "DIRECT_MP4", "HLS_MANIFEST", "DASH_MANIFEST", "OTHER_VIDEO"
    }]
    candidates.sort(key=downloader.candidate_priority)

    report = {
        "schema": "VideoInspector V3 menu55 integrated run v55",
        "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "analysis_session": session.name,
        "analysis_file": str(analysis_file),
        "candidate_count": len(candidates),
        "policy": {
            "only_new_session": True,
            "auto_download_candidate_limit": 1,
            "credential_values_saved": False,
            "credential_replay": False,
            "drm_bypass": False,
            "access_control_bypass": False,
            "key_validation_before_segments": True,
        },
        "items": [],
    }
    print(f"[2/4] New session: {session.name}")
    print(f"[3/4] Eligible video candidates: {len(candidates)}")
    if not candidates:
        report.update({"status": "NO_CANDIDATE", "finished_at_utc": datetime.now(timezone.utc).isoformat()})
        out = _write_report(session, report)
        print("[STATUS] NO CANDIDATE - no eligible direct/HLS/DASH video candidate was saved.")
        print(f"[REPORT] {out}")
        return 2

    # One best-ranked candidate per run avoids silently downloading unrelated
    # ads/trailers or every media URL discovered on a complex page.
    candidate = candidates[0]
    candidate["analysis_session"] = session.name
    kind = downloader.candidate_kind(candidate)
    title = downloader.candidate_title(candidate, 1)
    print(f"[SELECTED] {kind} | {title}")
    print(f"[URL] {downloader._redacted_evidence_url(candidate.get('url', ''))}")

    item = {"candidate_id": candidate.get("id"), "kind": kind, "title": title,
            "media_url": downloader._redacted_evidence_url(candidate.get("url", "")),
            "protection": {}, "download": {}, "verdict": "INCONCLUSIVE"}
    try:
        protection = downloader.diagnose_candidate_protection(candidate)
        item["protection"] = protection
        drm = protection.get("drm_classification", "")
        key_statuses = set(protection.get("key_http_statuses", []))
        if drm in ("DRM_CONFIRMED", "DRM_DECLARATION_CONFIRMED"):
            item["verdict"] = "BLOCKED_DRM_PROTECTED"
            item["download"] = {"result": {"status": "SKIPPED_DRM_PROTECTED",
                                             "reason": "DRM declaration confirmed; no bypass attempted"}}
        elif key_statuses.intersection({401, 403}):
            item["verdict"] = "BLOCKED_KEY_ACCESS_DENIED"
            item["download"] = {"result": {"status": "KEY_ACCESS_DENIED",
                                             "http_statuses": sorted(key_statuses)}}
        else:
            print("[4/4] Preflight passed. Existing downloader will validate any required key before segment transfer.")
            result = downloader.download_candidate(candidate, session, index=1)
            item["download"] = result
            status = ((result or {}).get("result") or {}).get("status", "UNKNOWN")
            item["verdict"] = "DOWNLOAD_SUCCESS" if status == "DOWNLOAD_SUCCESS" else status
    except KeyboardInterrupt:
        item["verdict"] = "CANCELLED_BY_USER"
        item["download"] = {"result": {"status": "CANCELLED_BY_USER"}}
        report["items"].append(item)
        report.update({"status": "CANCELLED", "finished_at_utc": datetime.now(timezone.utc).isoformat()})
        out = _write_report(session, report)
        print(f"[SAVED] {out}")
        return 130
    except Exception as exc:
        item["verdict"] = "DOWNLOAD_ERROR"
        item["error"] = f"{type(exc).__name__}: {exc}"
        item["traceback"] = traceback.format_exc(limit=5)

    report["items"].append(item)
    report.update({"status": item["verdict"], "finished_at_utc": datetime.now(timezone.utc).isoformat()})
    out = _write_report(session, report)
    print("\n" + "=" * 72)
    print(f"[MENU 55 RESULT] {report['status']}")
    print(f"[REPORT] {out}")
    print(f"[SESSION] {session}")
    print("[INFO] Only the highest-ranked candidate from this new session was processed.")
    return 0 if item["verdict"] == "DOWNLOAD_SUCCESS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
