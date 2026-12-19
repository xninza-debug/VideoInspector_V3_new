from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime, timezone, timedelta
from collections import Counter, defaultdict
from urllib.parse import urlsplit


def _parse_time(value):
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).astimezone(timezone.utc)
    except Exception:
        return None



def _page_key(value):
    try:
        p = urlsplit(str(value or ""))
        if p.scheme not in ("http", "https") or not p.netloc:
            return ""
        return f"{p.scheme.lower()}://{p.netloc.lower()}{p.path.rstrip('/') or '/'}"
    except Exception:
        return ""


def _event_context(row):
    event = row.get("event") or {}
    data = event.get("data") if isinstance(event.get("data"), dict) else event
    return {
        "page_key": _page_key(data.get("page_url") or data.get("page_url_at_event") or data.get("url")),
        "target_id": data.get("target_id") or data.get("targetId"),
        "page_id": data.get("page_id") or data.get("pageId"),
        "frame_id": data.get("frame_id") or data.get("frameId"),
    }


def build_hybrid_bundle(project_root: Path, run_dir: Path, started_at: datetime, ended_at: datetime):
    """Create a cross-linked, timestamp-sorted PIA + V3 FULL event view.

    Original RAW streams are never changed. The bundle is a derived index.
    """
    results = project_root / "results"
    analyzer_sessions = []
    for session in results.glob("analysis_*"):
        if not session.is_dir():
            continue
        manifest_path = session / "session_manifest.json"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        session_start = _parse_time(manifest.get("started_at"))
        if session_start and started_at - timedelta(minutes=2) <= session_start <= ended_at + timedelta(minutes=2):
            analyzer_sessions.append({"path": session, "manifest": manifest, "started": session_start})

    combined = []
    pia_file = run_dir / "RAW" / "events.jsonl"
    if pia_file.exists():
        with pia_file.open("r", encoding="utf-8") as fp:
            for line in fp:
                try:
                    event = json.loads(line)
                    combined.append({"source_module": "PIA", "timestamp": event.get("at") or event.get("received_at_utc"),
                                     "event_type": event.get("type", "UNKNOWN"), "event": event})
                except Exception:
                    continue

    session_links = []
    for item in analyzer_sessions:
        session = item["path"]
        count = 0
        for event_file in session.rglob("events_*.jsonl"):
            try:
                with event_file.open("r", encoding="utf-8") as fp:
                    for line in fp:
                        try:
                            event = json.loads(line)
                            combined.append({"source_module": "V3_FULL", "timestamp": event.get("timestamp"),
                                             "event_type": event.get("event_type", "UNKNOWN"),
                                             "analysis_session": session.name, "event": event})
                            count += 1
                        except Exception:
                            continue
            except OSError:
                continue
        session_links.append({"analysis_session": session.name, "manifest": str(session / "session_manifest.json"),
                              "event_count": count, "analysis_report": str(session / "analysis" / "report.html")})

    combined.sort(key=lambda x: x.get("timestamp") or "")

    # Cross-module correlation is evidence-based, not a forced one-to-one merge.
    # First match exact page/target identifiers; then report same-page temporal
    # proximity separately so coincidental matches are not presented as identity.
    pia_rows = [x for x in combined if x["source_module"] == "PIA"]
    v3_rows = [x for x in combined if x["source_module"] == "V3_FULL"]
    pia_context = [(x, _event_context(x), _parse_time(x.get("timestamp"))) for x in pia_rows]
    v3_context = [(x, _event_context(x), _parse_time(x.get("timestamp"))) for x in v3_rows]
    exact_links = 0
    same_page_pairs = 0
    nearby_page_pairs = 0
    page_index = defaultdict(list)
    for row, ctx, ts in pia_context:
        if ctx["page_key"]:
            page_index[ctx["page_key"]].append((row, ctx, ts))
    for row, ctx, ts in v3_context:
        if not ctx["page_key"]:
            continue
        matches = page_index.get(ctx["page_key"], [])
        if not matches:
            continue
        same_page_pairs += len(matches)
        exact = [m for m in matches if
                 (ctx["target_id"] and ctx["target_id"] == m[1]["target_id"]) or
                 (ctx["page_id"] and ctx["page_id"] == m[1]["page_id"]) or
                 (ctx["frame_id"] and ctx["frame_id"] == m[1]["frame_id"])]
        if exact:
            exact_links += 1
        if ts is not None and any(m[2] is not None and abs((ts-m[2]).total_seconds()) <= 5 for m in matches):
            nearby_page_pairs += 1

    hybrid_dir = run_dir / "HYBRID"
    analysis_dir = run_dir / "ANALYSIS"
    summary_dir = run_dir / "SUMMARY"
    hybrid_dir.mkdir(parents=True, exist_ok=True)
    analysis_dir.mkdir(parents=True, exist_ok=True)
    summary_dir.mkdir(parents=True, exist_ok=True)
    combined_path = hybrid_dir / "combined_events.jsonl"
    with combined_path.open("w", encoding="utf-8") as fp:
        for row in combined:
            fp.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")
    counts = Counter(row["source_module"] + ":" + row["event_type"] for row in combined)
    analysis = {"schema": "V3 PIA-HYBRID merged analysis v1", "event_count": len(combined),
                "source_counts": dict(Counter(row["source_module"] for row in combined)),
                "event_type_counts": dict(counts), "analyzer_sessions": session_links,
                "cross_module_correlation": {
                    "method": "normalized source-page URL; exact target/page/frame ID equality when present; same-page temporal proximity within 5 seconds reported separately",
                    "pia_events_with_page_context": sum(bool(c[1]["page_key"]) for c in pia_context),
                    "v3_events_with_page_context": sum(bool(c[1]["page_key"]) for c in v3_context),
                    "same_page_pair_count": same_page_pairs,
                    "same_page_within_5_seconds_count": nearby_page_pairs,
                    "events_with_exact_identifier_match": exact_links,
                    "identity_warning": "A same-page or time-near match is correlation evidence only, not proof that PIA and V3 observed the same browser object."
                },
                "combined_events": str(combined_path),
                "limitations": ["PIA browser tab/frame IDs and Playwright page IDs are not guaranteed to be the same identifier.",
                                "A page URL match is not proof of the same tab, player, or media request.",
                                "The combined stream is timestamp ordered, not a claim that every PIA event has a one-to-one V3 event match.",
                                "Original PIA and V3 RAW files remain authoritative and unchanged."]}
    (analysis_dir / "hybrid_analysis.json").write_text(json.dumps(analysis, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {"schema": "V3 PIA-HYBRID summary v1", "started_at_utc": started_at.isoformat(),
               "ended_at_utc": ended_at.isoformat(), "status": "MERGED", "event_count": len(combined),
               "pia_event_count": analysis["source_counts"].get("PIA", 0),
               "v3_event_count": analysis["source_counts"].get("V3_FULL", 0),
               "analyzer_sessions": session_links, "combined_event_file": str(combined_path),
               "cross_module_correlation": analysis["cross_module_correlation"]}
    (summary_dir / "hybrid_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary
