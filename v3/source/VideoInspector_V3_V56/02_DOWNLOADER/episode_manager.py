from __future__ import annotations
import json, re
from pathlib import Path
from urllib.parse import urlsplit
from datetime import datetime, timezone


def page_key(value):
    try:
        p = urlsplit(str(value or ""))
        if not p.scheme or not p.netloc:
            return ""
        path = p.path.rstrip("/") or "/"
        return f"{p.scheme.lower()}://{p.netloc.lower()}{path}"
    except Exception:
        return ""


def _first(item, *keys):
    for key in keys:
        value = item.get(key)
        if value not in (None, ""):
            return value
    return None


def parse_episode_identity(*values):
    """Read explicit season/episode markers only; never infer from series IDs."""
    text = " ".join(str(v) for v in values if v not in (None, ""))
    season = episode = None
    for pattern in (
        re.compile(r"(?i)\bS(\d{1,3})\s*[-_. ]?E(\d{1,4})\b"),
        re.compile(r"(?i)\bseason\s*(\d{1,3})\D{0,8}(?:episode|ep\.?|e)\s*(\d{1,4})\b"),
        re.compile(r"시즌\s*(\d{1,3})\D{0,8}(?:제\s*)?(\d{1,4})\s*(?:회|화)"),
    ):
        m = pattern.search(text)
        if m:
            season, episode = int(m.group(1)), int(m.group(2)); break
    if episode is None:
        for pattern in (r"제\s*(\d{1,4})\s*(?:회|화)", r"(?:episode|ep\.?|회차)\s*[:#_-]?\s*(\d{1,4})\b", r"\b(\d{1,4})\s*(?:회|화)\b", r"(?:^|[/_-])(?:episode|ep)[/_-]?(\d{1,4})(?:[/_.-]|$)"):
            m = re.search(pattern, text, re.I)
            if m:
                episode = int(m.group(1)); break
    if season is None:
        m = re.search(r"(?i)(?:\bS|시즌\s*)(\d{1,3})\b", text)
        if m: season = int(m.group(1))
    return season, episode


def load_episode_rows(session_dir: Path):
    report = session_dir / "analysis" / "separate_tab_analysis.json"
    if not report.exists(): return report, []
    data = json.loads(report.read_text(encoding="utf-8"))
    rows, seen = [], set()
    for item in data.get("episode_link_candidates", []):
        if not isinstance(item, dict): continue
        url = _first(item, "url", "href", "target_url", "episode_url", "link", "data_href", "data_url", "data_episode_url")
        key = page_key(url)
        if not key or key in seen: continue
        seen.add(key)
        title = str(_first(item, "label", "text", "title", "aria_label", "context") or "").strip()
        season_hint, episode_hint = parse_episode_identity(title, item.get("context"), item.get("aria_label"), item.get("data"), url)
        if episode_hint is None and re.match(r"^\s*E\d+\s*[-:：]", title, re.I): number = None
        else: number = episode_hint if episode_hint is not None else _first(item, "episode_number_hint", "episode", "episode_number", "number")
        season = season_hint if season_hint is not None else _first(item, "season", "season_number", "season_number_hint")
        rows.append({"episode_id": f"EP{len(rows)+1:04d}", "title": title or f"회차 {len(rows)+1}",
                     "episode_number": int(number) if str(number).isdigit() else None,
                     "season": int(season) if str(season).isdigit() else season,
                     "url": str(url), "page_key": key,
                     "source_page": _first(item, "page_url_at_event", "page_url", "source_url"),
                     "identity_status": "EXPLICIT" if episode_hint is not None else "TITLE_ONLY",
                     "identity_evidence": {"title": title, "url": str(url), "season_detected": season is not None, "episode_detected": number is not None},
                     "source_event": item})
    return report, rows


def _candidate_page_evidence(candidate):
    values = [candidate.get("page_url"), candidate.get("episode_url"), candidate.get("frame_url")]
    values.extend(candidate.get("source_page_urls") or [])
    ctx = candidate.get("request_context") or {}
    values.extend([ctx.get("referer"), ctx.get("referrer"), ctx.get("document_url"), ctx.get("initiator_url")])
    return {page_key(x) for x in values if page_key(x)}


def attach_episode_metadata(session_dir: Path, candidates: list[dict]):
    report, episodes = load_episode_rows(session_dir)
    by_page = {ep["page_key"]: ep for ep in episodes}
    mapped = []
    for candidate in candidates:
        evidence = _candidate_page_evidence(candidate)
        matches = [by_page[k] for k in evidence if k in by_page]
        # Only assign when the evidence resolves to exactly one episode.
        unique = {ep["episode_id"]: ep for ep in matches}
        if len(unique) != 1: continue
        ep = next(iter(unique.values()))
        candidate.update({"episode_id": ep["episode_id"], "episode_title": ep["title"],
                          "episode_number": ep["episode_number"], "season": ep["season"],
                          "episode_url": ep["url"], "episode_mapping_status": "EXACT_PAGE_OR_REFERER_MATCH",
                          "episode_mapping_evidence": sorted(evidence & {ep["page_key"]})})
        mapped.append(candidate)
    return report, episodes, mapped


def write_episode_catalog(session_dir: Path, candidates: list[dict], output_path: Path | None = None):
    report, episodes = load_episode_rows(session_dir)
    _, _, mapped = attach_episode_metadata(session_dir, candidates)
    by_id = {}
    for c in mapped: by_id.setdefault(c.get("episode_id"), []).append(c)
    catalog = []
    for ep in episodes:
        media = by_id.get(ep["episode_id"], [])
        media.sort(key=lambda x: (0 if str(x.get("category", "")).upper() == "MEDIA_MANIFEST" else 1, str(x.get("url", ""))))
        catalog.append({**ep, "media_mapping_status": "MAPPED" if media else "NOT_CAPTURED", "media_candidates": media,
                        "download_ready": bool(media)})
    payload = {"schema": "VideoInspector V3 episode download catalog v3", "created_at_utc": datetime.now(timezone.utc).isoformat(),
               "analysis_session": session_dir.name, "source_report": str(report), "episode_count": len(catalog),
               "mapped_episode_count": sum(x["download_ready"] for x in catalog),
               "unmapped_episode_count": sum(not x["download_ready"] for x in catalog), "episodes": catalog,
               "mapping_rule": "Exact normalized episode page URL, source page URL, frame URL or observed Referer match; ambiguous matches are not assigned.",
               "download_workflow": "Mapped media candidates are merged into the persistent downloader candidate list and retain episode title/number for output naming.",
               "limitation": "A link-only episode without captured media requests cannot be downloaded until that episode is opened and played in the authorized logged-in browser session."}
    if output_path is None:
        root = session_dir.parent / "DOWNLOADER" / "episode_catalogs"; root.mkdir(parents=True, exist_ok=True)
        output_path = root / f"episode_catalog_{session_dir.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_path, payload
