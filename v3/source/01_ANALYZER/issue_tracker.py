"""Evidence-based, incremental issue index for VideoInspector V3.

Raw JSONL files remain authoritative and are never modified. This module stores
only derived issue records and file fingerprints under results/issues/.
"""
import argparse
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def _stable_id(category, file_name, line_no, event):
    seed = "|".join([
        category, str(file_name), str(line_no),
        str(event.get("request_id") or event.get("data", {}).get("request_id") or ""),
        str(event.get("sequence") or ""),
    ])
    return "I-" + hashlib.sha1(seed.encode("utf-8", "replace")).hexdigest()[:12].upper()


def _event_issues(event, file_name, line_no):
    data = event.get("data") or {}
    typ = str(event.get("event_type") or "").upper()
    payload = {**data}
    category = None
    severity = "MEDIUM"
    title = ""
    evidence = []

    status = data.get("status") or data.get("http_status") or data.get("response_status")
    try:
        status_int = int(status)
    except (TypeError, ValueError):
        status_int = None

    text = " ".join(str(data.get(k) or "") for k in
                    ("url", "request_url", "error", "message", "reason", "content_type")).lower()

    if status_int in (403, 429):
        category = "HTTP_ACCESS_RESTRICTED"
        severity = "HIGH"
        title = f"HTTP {status_int} response observed"
        evidence.append(f"HTTP status={status_int}; browser observation and downloader result must be compared separately.")
    elif "frame was detached" in text or "frame_detached" in typ.lower():
        category = "PLAYER_FRAME_DETACHED"
        title = "Player/frame detached during observation"
        evidence.append("Frame detachment was explicitly recorded.")
    elif typ in {"PLAYER_FRAME_UNAVAILABLE", "PLAYER_OBSERVATION_FAILED"} or "observable" in data and data.get("observable") is False:
        category = "PLAYER_NOT_OBSERVED"
        title = "Player was not observable at this observation point"
        evidence.append(str(data.get("reason") or data.get("error") or "No explicit reason supplied."))
    elif "disable-devtool" in text or "cordclip" in text or "not allowed" in text:
        category = "PROTECTION_INTERSTITIAL"
        severity = "HIGH"
        title = "Protection/interstitial indicator observed"
        evidence.append("Indicator recorded; no bypass or evasion is attempted.")
    elif any(x in text for x in ("segment_list_", "sprite_", "thumbnail")) and (
        "image/png" in text or "image/jpeg" in text or ".png" in text or ".jpg" in text
    ):
        category = "IMAGE_MEDIA_CLASSIFICATION_REVIEW"
        title = "Image-like resource with media-adjacent naming"
        evidence.append("Verify image role separately; filename alone does not establish video-segment status.")
    elif typ in {"NETWORK_REQUEST_FAILED", "REQUEST_FAILED", "NETWORK_FAILED"}:
        category = "NETWORK_REQUEST_FAILED"
        severity = "HIGH"
        title = "Network request failure recorded"
        evidence.append(str(data.get("error") or data.get("failure") or "Failure event recorded."))

    if not category:
        return None

    url = data.get("url") or data.get("request_url") or ""
    return {
        "issue_id": _stable_id(category, file_name, line_no, event),
        "category": category,
        "severity": severity,
        "title": title,
        "status": "OPEN",
        "source": {
            "file": str(file_name),
            "line": line_no,
            "sequence": event.get("sequence"),
            "timestamp": event.get("timestamp"),
            "event_type": typ,
            "request_id": data.get("request_id") or event.get("request_id"),
            "url": url,
            "host": data.get("host") or "",
        },
        "evidence": evidence,
        "first_seen_utc": datetime.now(timezone.utc).isoformat(),
    }


def build_issue_index(session_dir, events, event_files):
    session_dir = Path(session_dir)
    out_dir = session_dir / "analysis" / "issues"
    out_dir.mkdir(parents=True, exist_ok=True)

    fingerprints = {}
    for fp in event_files:
        rel = str(fp.relative_to(session_dir))
        digest = hashlib.sha256()
        line_count = 0
        with fp.open("rb") as stream:
            for line in stream:
                digest.update(line)
                if line.strip():
                    line_count += 1
        fingerprints[rel] = {
            "sha256": digest.hexdigest(),
            "size_bytes": fp.stat().st_size,
            "nonempty_lines": line_count,
        }

    # Reuse issue records for unchanged files. Only new/modified JSONL files
    # are rescanned by the issue engine; the full analyzer still reads raw data
    # for its normal reports, but issue triage avoids repeating the same scan.
    fp_path = out_dir / "file_inventory.json"
    previous_inventory = {}
    if fp_path.exists():
        try:
            previous_inventory = json.loads(fp_path.read_text(encoding="utf-8")).get("files", {})
        except Exception:
            previous_inventory = {}
    issues_path = out_dir / "issues.jsonl"
    previous_issues = []
    if issues_path.exists():
        try:
            previous_issues = [json.loads(x) for x in issues_path.read_text(encoding="utf-8").splitlines() if x.strip()]
        except Exception:
            previous_issues = []

    current_names = set(fingerprints)
    changed_names = {
        name for name, meta in fingerprints.items()
        if name not in previous_inventory or previous_inventory[name].get("sha256") != meta["sha256"]
    }
    unchanged_issues = [
        row for row in previous_issues
        if row.get("source", {}).get("file") in current_names
        and row.get("source", {}).get("file") not in changed_names
    ]
    issues = list(unchanged_issues)
    for fp in event_files:
        rel = str(fp.relative_to(session_dir))
        if rel not in changed_names:
            continue
        with fp.open("r", encoding="utf-8") as stream:
            for line_no, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    event = json.loads(line)
                except Exception:
                    continue
                issue = _event_issues(event, rel, line_no)
                if issue:
                    issues.append(issue)

    # Add cross-record duplicate candidate hints without deleting candidates.
    candidates = {}
    for issue in issues:
        src = issue["source"]
        url = src.get("url")
        if url:
            candidates.setdefault(url, []).append(issue)
    for url, rows in candidates.items():
        if len(rows) > 1:
            for row in rows:
                row.setdefault("related_issue_ids", []).extend(
                    x["issue_id"] for x in rows if x["issue_id"] != row["issue_id"]
                )

    counts = Counter(x["category"] for x in issues)
    # Keep every evidence pointer, but also provide grouped counts so repeated
    # polling observations are not mistaken for distinct root-cause incidents.
    grouped = {}
    for issue in issues:
        src = issue.get("source", {})
        key = (issue.get("category"), src.get("host") or "", src.get("url") or "",
               src.get("event_type") or "", tuple(issue.get("evidence", [])))
        grouped.setdefault(key, []).append(issue)
    grouped_counts = Counter(key[0] for key in grouped)
    grouped_rows = [{"category": key[0], "host": key[1], "url": key[2],
                     "event_type": key[3], "occurrences": len(rows),
                     "issue_ids": [x["issue_id"] for x in rows]}
                    for key, rows in grouped.items()]
    summary = {
        "schema_version": "1.0",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "raw_files_indexed": len(fingerprints),
        "issue_count": len(issues),
        "category_counts": dict(sorted(counts.items())),
        "deduplicated_category_counts": dict(sorted(grouped_counts.items())),
        "unique_issue_group_count": len(grouped_rows),
        "repeated_evidence_occurrences": max(0, len(issues) - len(grouped_rows)),
        "severity_counts": dict(Counter(x["severity"] for x in issues)),
        "raw_files_modified_since_previous_run": [],
        "note": "Issues are evidence pointers, not proof of root cause. Raw JSONL remains authoritative.",
    }

    fp_path = out_dir / "file_inventory.json"
    summary["raw_files_modified_since_previous_run"] = [
        name for name, meta in fingerprints.items()
        if name in previous_inventory and previous_inventory[name].get("sha256") != meta["sha256"]
    ]
    summary["new_raw_files_since_previous_run"] = [
        name for name in fingerprints if name not in previous_inventory
    ]
    summary["issue_files_rescanned"] = len(changed_names)
    summary["issue_files_reused"] = max(0, len(fingerprints) - len(changed_names))

    (out_dir / "issues_grouped.json").write_text(
        json.dumps({"groups": grouped_rows, "group_count": len(grouped_rows),
                    "raw_evidence_issue_count": len(issues)}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "issues.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in issues),
        encoding="utf-8",
    )
    (out_dir / "issues_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "issue_index.json").write_text(
        json.dumps({
            "categories": {k: [x["issue_id"] for x in issues if x["category"] == k]
                           for k in sorted(counts)},
            "by_severity": {k: [x["issue_id"] for x in issues if x["severity"] == k]
                            for k in ("HIGH", "MEDIUM", "LOW")},
        }, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (out_dir / "file_inventory.json").write_text(
        json.dumps({"files": fingerprints}, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return {"summary": summary, "issues": issues, "directory": str(out_dir)}


def main():
    parser = argparse.ArgumentParser(description="Review indexed VideoInspector issues.")
    parser.add_argument("session", help="analysis session directory")
    parser.add_argument("--category", help="show only one issue category")
    parser.add_argument("--severity", choices=["HIGH", "MEDIUM", "LOW"])
    args = parser.parse_args()
    path = Path(args.session) / "analysis" / "issues" / "issues.jsonl"
    if not path.exists():
        raise SystemExit(f"Issue index not found: {path}; run analyze_results.py first.")
    shown = 0
    with path.open("r", encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if args.category and row["category"] != args.category:
                continue
            if args.severity and row["severity"] != args.severity:
                continue
            print(f'{row["issue_id"]} [{row["severity"]}] {row["category"]} '
                  f'{row["source"]["file"]}:{row["source"]["line"]} - {row["title"]}')
            shown += 1
    print(f"표시된 이슈: {shown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
