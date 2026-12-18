from __future__ import annotations
import json
from pathlib import Path
from urllib.parse import urlsplit
from datetime import datetime, timezone

SITE_ALIASES = {
    "MIMITV": ("mimitv",),
    "COKCOKTV": ("cokcok",),
    "MVKING": ("mvking",),
    "TVMON": ("tvmon",),
    "AV19": ("av19",),
}


def _host(value):
    try:
        return (urlsplit(str(value or "")).hostname or "").lower()
    except Exception:
        return ""


def _site_for(value):
    host = _host(value)
    for site, aliases in SITE_ALIASES.items():
        if any(alias in host for alias in aliases):
            return site
    return None


def build_site_media_matrix(session_dir, events, media_items):
    """Evidence-only five-site x movie/drama matrix. No success is inferred."""
    session_dir = Path(session_dir)
    rows = {site: {"site": site, "page_events": 0, "player_events": 0,
                   "network_requests": 0, "network_responses": 0,
                   "media_candidates": 0, "manifest_candidates": 0,
                   "episode_link_candidates": 0, "pia_events": 0,
                   "movie": {"status": "NO_EVIDENCE_IN_SESSION"},
                   "drama": {"status": "NO_EVIDENCE_IN_SESSION"}}
            for site in SITE_ALIASES}
    for event in events:
        d = event.get("data") or {}
        site = _site_for(d.get("page_url_at_event") or d.get("page_url") or d.get("url") or d.get("frame_url"))
        if not site:
            continue
        typ = event.get("event_type", "")
        if typ in {"PAGE_CREATED", "PAGE_NAVIGATED", "PAGE_STATE", "FRAME_NAVIGATED", "PAGE_FOCUS_CHANGED"}:
            rows[site]["page_events"] += 1
        if typ.startswith("PLAYER_"):
            rows[site]["player_events"] += 1
        if typ == "NETWORK_REQUEST": rows[site]["network_requests"] += 1
        if typ == "NETWORK_RESPONSE": rows[site]["network_responses"] += 1
        if "PIA" in typ or d.get("source") == "PIA": rows[site]["pia_events"] += 1
    for item in media_items:
        site = _site_for(item.get("page_url_at_event") or item.get("page_url") or item.get("url"))
        if not site: continue
        rows[site]["media_candidates"] += 1
        if item.get("category") == "MEDIA_MANIFEST": rows[site]["manifest_candidates"] += 1
    separate = session_dir / "analysis" / "separate_tab_analysis.json"
    if separate.exists():
        try:
            candidates = json.loads(separate.read_text(encoding="utf-8")).get("episode_link_candidates", [])
            for item in candidates:
                site = _site_for(item.get("page_url_at_event") or item.get("page_url") or item.get("url"))
                if site: rows[site]["episode_link_candidates"] += 1
        except Exception:
            pass
    for row in rows.values():
        if row["media_candidates"]:
            row["movie"]["status"] = "MEDIA_EVIDENCE_FOUND_REQUIRES_TITLE_TYPE_CONFIRMATION"
        if row["episode_link_candidates"]:
            row["drama"]["status"] = "EPISODE_LINK_CANDIDATES_FOUND_REQUIRES_EPISODE_PAGE_MAPPING"
        elif row["player_events"] and not row["media_candidates"]:
            row["movie"]["status"] = "PLAYER_OBSERVED_MEDIA_NOT_MAPPED"
        row["download_status"] = "NOT_TESTED_BY_ANALYZER"
        row["interpretation"] = "NO_EVIDENCE_IN_SESSION means no matching evidence was found in this run; it does not prove the site cannot be analyzed."
    result = {
        "schema": "VideoInspector V3 site media matrix v1",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "session": session_dir.name,
        "sites": list(rows.values()),
        "required_test_matrix": [
            {"site": site, "content_type": kind, "required_checks": [
                "page/player observation", "network/media candidate capture", "title/episode metadata mapping",
                "downloadability diagnosis", "actual download and file validation"]}
            for site in SITE_ALIASES for kind in ("MOVIE", "DRAMA")
        ],
        "important": "분석 기록, 영상정보 확보, 다운로드 가능성, 실제 다운로드 성공을 서로 다른 단계로 판정합니다. 이 보고서는 실제 다운로드 성공을 선언하지 않습니다."
    }
    out = session_dir / "analysis" / "site_media_matrix.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return out, result
