# VideoInspector V3 - PROJECT CONTROL

**CURRENT BUILD: V19 — 2026-12-03-live-collection-600kb-v19**

This document describes the current build. Older V8/V9/V10/V11/V12/V13 notes below are historical changelog entries only; they are not separate active code branches. `VERSION.txt` is the authoritative human-readable build identifier.

## Current goal
Browser observation and collection audit tool. It does not assume a video URL, extension, filename, MIME type, or player architecture in advance.

## Operating model
1. Close all Chrome Beta processes.
2. Run `start_chrome_beta.bat`.
3. Browse manually and complete login/bot checks.
4. Run `python main.py` once for the analysis session.
5. V3 attaches to the existing Chrome Beta through CDP.
6. V3 observes all attached tabs/pages, new tabs/windows, frames, navigation, network, and native media/player state.
7. Press Enter in V3 to stop the session.
8. V3 closes/finalizes raw evidence and automatically runs the offline analyzer.

## Multi-site / multi-tab rule
A single `main.py` run is one session. Moving between sites, opening new tabs/windows, popup/popunder pages, or navigating iframes does not require restarting V3. Every observable page/frame remains part of the same session and is related with stable IDs where possible.

## Raw event rule — non-negotiable
- Every observed request/response/event is preserved in the raw JSONL stream.
- Repeated requests are never dropped, sampled, replaced, or aggregated.
- Chunking is a storage mechanism only; it never changes event content or sequence.
- Pattern/burst information is recorded as additional events, not as a replacement for raw events.
- Offline classification and aggregation happen only after collection.

## Relationship rule
The collector records stable session/page/frame/request/player identifiers where available, plus opener, parent-frame, navigation, redirect, referrer/header, and timing evidence. Relationships are labeled by the analyzer as `CONFIRMED`, `PROBABLE`, `INFERRED`, or `UNKNOWN`. Weak evidence must never be presented as certainty.

## Player/media rule
Do not treat a URL extension as proof of media type. Analysis combines URL/path, MIME, status, headers, range information, request timing, repeated patterns, player/frame relationships, and native media state. Blob URLs are recorded as blob references and are not assumed to be the real network media source.

## Shutdown rule
V3 must never close the user's Chrome Beta. Shutdown must be visible in the console: stop requested, player stopped, browser listeners detached, collectors saved, event log flushed, Playwright connection stopped, offline analysis/report generated, and final completion/error status reported.

## Results
Each session is written under `results/analysis_YYYYMMDD_HHMMSS_<id>/`.

Typical structure:
```text
session/
  session_manifest.json
  events_0001.jsonl ...              # session/system events without page URL
  events_manifest.json
  summary.json
  sites/
    <safe-domain>/
      <page-url-folder>/
        events_0001.jsonl ...
  analysis/
    summary.json
    media_analysis.json
    resource_inventory.json
    patterns.json
    player_analysis.json
    relationships.json
    popup_analysis.json
    frame_analysis.json
    collection_audit.json
    timeline.json
    report.md
    report.html
```

Each raw event is written exactly once: page-attributed events go to the site/page JSONL; events without page URL context remain in the session-level JSONL. The recursive analyzer reads this single authoritative copy of every event.

## V18 storage update
- URL-scoped raw event files are authoritative for page-attributed events.
- A page folder is derived from the event-time top-level `page_url`; the exact URL is retained in `events_manifest.json`.
- The folder name uses a readable path slug plus a short URL digest to prevent query-string/path collisions.
- New tabs/windows continue to receive separate `page_id` values and retain `opener_page_id`; iframes remain inside the owning page's folder and are separated by `frame_id`/`parent_frame_id`.
- The default event chunk limit is 600 KiB (614,400 bytes). Count-based rotation is disabled by default.
- Manifest-body capture remains bounded as in V17; media segment bodies are not newly captured.

## Manual offline analysis
```bat
python analyze_results.py results\analysis_YYYYMMDD_HHMMSS_<id>
```

## Important
`results/`, `__pycache__/`, and the local Chrome profile are runtime/generated data and are not required in the source distribution ZIP.


## V3 improvement scope in this build
- Player identification combines native media, known DOM wrappers, script URLs and global signatures.
- Media-role classification is a hint only; `UNKNOWN` and `MAIN_VIDEO_CANDIDATE` remain intentionally conservative.
- Foreground/background evidence is collected from `document.visibilityState` and `document.hasFocus()` for every attached page.
- Network request states are correlated by request ID across request, response, finish and failure events.
- Offline media classification combines response MIME, resource type, range metadata, URL patterns and extensions.
- Shutdown reports collector completion and final flush/save status.

Security header/cookie masking is intentionally not changed in this build per the current task scope.


## V9 analysis scope and limitations
- Player observation traverses the document and accessible open Shadow DOM roots.
- Native media observations include `<source>` children, `src`/`currentSrc`, `srcObject`, and `mediaKeys` presence.
- Response-only media-like events are retained with an explicit uncorrelated status.
- Analysis candidate output is not capped at 5,000 entries.
- Collection quality `GOOD` means basic event-stream integrity only; it does not establish complete observability.
- Closed Shadow DOM, worker/service-worker network paths, WebSocket payloads, WebRTC, DRM, and canvas/WebGL playback remain separate instrumentation gaps.
- Download-related code is outside the V9 change scope.


## V10 analysis additions
- Media candidates include both the observed page site and the actual media source host.
- Where a candidate is correlated with a native media player, its duration is attached.
- Under-2-MB files and linked players under 60 seconds receive a possible-ad review flag only.
- No size/duration filter removes candidates; full collection remains the rule.
- The 2 MB threshold is provisional and should be reassessed against real target-site results.

## V11 analysis classification update
- Added `analysis/resource_inventory.json`, indexing all observed network request resources and response-only resources, not just media candidates.
- Resource categories separate media files/data, HLS/DASH manifests, media segments, images, subtitles, fonts, CSS, scripts, text, JSON/API and unknown resources.
- Explicit auxiliary MIME/extensions/resource types take precedence over weak generic media/range/size evidence.
- Player duration fields now explicitly mean linked-player context duration, never the duration of an individual network segment/file.
- Player association requires stronger page/frame/time evidence; weak page-only or distant temporal matches remain unlinked.
- Ad-review hints apply only to plausible media payloads. Ordinary segments and auxiliary resources are not treated as short ads solely because they are small.
- Raw event JSONL remains lossless and authoritative. No resource is filtered from collection.
- `download_test.py` is unchanged; downloader work remains deferred.
- V11 tests: compile, smoke, shutdown callback, analysis coverage, and analysis classification.


## V12 event-context linkage
- Added event-time `page_title` to page/frame context where the browser page is available.
- Added resource `file_name` extraction from URL path and response `Content-Disposition`.
- Media candidates now expose `resource_file_name` and the observed page title/URL/site in `site_relation`.
- Reports show filename and page title for easier human identification before any future download logic.
- Filename/title are contextual evidence only; they do not independently establish a media relationship.
- `download_test.py` remains unchanged.


## V14 update — current build
- All network-resource attribution uses event-time page URL/title/site/frame context whenever that context exists on the request/response event.
- `resource_inventory.json` no longer derives historical `page_site` from the later mutable state of `pages[page_id]`.
- Resource inventory now records `page_url_at_event`, `page_title_at_event`, `page_site_at_event`, `frame_url_at_event`, `file_size_bytes`, and `file_size_display` consistently.
- Response-only resources use the same event-time attribution rules.
- Media candidates continue to use event-time context for `site_relation`, so the page/site that initiated the request remains separate from the media/CDN host.
- Media-related blob/script resources remain observable but are not promoted to downloadable media merely because they contain a blob URL; classification remains category-aware and conservative.
- Version/build metadata is synchronized to V14. Historical V8-V13 notes are retained only as changelog documentation.
- `download_test.py` is unchanged; downloader work remains deferred.


## V16 download-analysis contract
- `download_manifest.json` is analysis evidence for a future separate downloader; it is not a download command.
- Child resources are correlated against browser-observed request/response URLs. No observation means `NOT_OBSERVED`, not assumed available.
- MIME and HTTP metadata are not byte-signature verification. No media segment bodies are captured.
- Player links require matching page/frame/time evidence; weak links remain `UNKNOWN`.
- Public GitHub secret/token masking is deliberately deferred and is not part of V16.


## V19 update — live collection and event-stream integrity
- Default JSONL chunk limit changed to 600 KiB (614,400 bytes); rotation occurs only at JSONL event-line boundaries. A single event larger than the limit is kept intact in its own chunk.
- CMD shows a live dashboard with total events, events/second, accumulated storage bytes, root/page event counts, event-type counts, and the largest page folders. Enter stops collection; Ctrl+C follows the existing safe shutdown path.
- Fixed V18 duplicate raw storage: page-attributed events were written to both the session root stream and the site/page stream, while the recursive analyzer read both. V19 writes each event to exactly one authoritative stream: page-attributed events only to their site/page file; context-free session/system events only to root.
- Manifest and summary explicitly report root and page-attributed event counts and state that root does not contain page-event copies.
- No event sampling, aggregation, or dropping was introduced. Existing page/frame/player/network observation behavior and Chrome Beta attach-only shutdown behavior are retained.
