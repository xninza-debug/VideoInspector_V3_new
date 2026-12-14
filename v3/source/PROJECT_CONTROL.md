# VideoInspector V3 - PROJECT CONTROL

**CURRENT BUILD: V43 — 2026-12-10-adaptive-interference-recovery**

This document describes the current build. Older V8/V9/V10/V11/V12/V13 notes below are historical changelog entries only; they are not separate active code branches. `VERSION.txt` is the authoritative human-readable build identifier.

## V43 adaptive interference and recovery additions
- Adds independent diagnosis and recovery-policy components in `adaptive_interference_engine.py`.
- Diagnoses observable player removal, explicit visible interference notices, repeated navigation and frame-set changes; no automation hiding or access-control bypass.
- Keeps previously found iframe candidates available for later fallback; original page remains primary and tab creation remains bounded.
- Reuses exact browser-observed Referer only for the matching target navigation; does not fabricate headers.
- Playback verification requires `currentTime` progression; the derived report compares source and separate tabs.
- DASH reuses observed non-secret request context; HLS cancellation and separate-audio assembly are now cooperative.
- Summary and quality reports distinguish a correctly unused fallback from a failed requested fallback.

## V42 download-manager additions
- Direct HTTP, HLS and DASH transfers use cooperative cancellation checks during network reads, retries, assembly and FFmpeg muxing.
- Network read timeout is bounded to 12 seconds so workers can observe cancellation after a blocked read returns.
- Direct-file CMD progress reports bytes, known total size, percentage and speed; transfer, merge and validation states are separated.
- `[3]` accepts multiple excluded candidate numbers; excluded entries are persisted as `SKIPPED_BY_USER`, not failures.
- After each batch the same candidate list is shown again; `[Q]` remains the only exit action.
- `quality_report.json` and `quality_dashboard.html` are refreshed with batch outcomes and intentional exclusions.

## V37 additions
- Browser request context records Cookie presence/names/count, session-scoped fingerprint, Referer, Origin, User-Agent, Accept, Range and Sec-Fetch metadata; credential values are redacted before persistence.
- Direct downloader and HLS result reports compare browser-observed request context with the standalone request and preserve uncertainty for HTTP 403.
- Nested frame DOM scan, richer episode-link evidence, and independent-tab HTML5 playback telemetry distinguish OPENED from PLAYING.
- Quality reports reconcile download outcomes and are refreshed after download attempts.

## V26 additions
- Identical canonical media URLs are merged into one candidate even when found in both page analysis and player trace.
- Original source site and media CDN are kept as separate fields; output folders use the source page host.
- Explicit video-title metadata is preferred over a generic page title.
- `main.py`, `download_test.py` and `analyze_results.py` automatically mirror their CMD output into `results/cmd 분석 결과값 YYMMDD_HHMM_<sites>.txt`.
- Requests pending for 15 seconds emit `NETWORK_REQUEST_STALLED`; this is a delay observation, not proof of rate limiting.
- Cached Playwright request/response headers are used to avoid `all_headers()` protocol round-trips during CDP shutdown.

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


## V20 — evidence-based analysis reporting
- Adds `analysis/analysis_status.json` and extends both `report.md` and `report.html` with raw JSONL file-read coverage, parsed event counts, parse/sequence errors, analysis item status, media file/URL/name/size/MIME/HTTP/player evidence, and follow-up requirements.
- Distinguishes observed metadata and download candidates from an actual completed-file download test. Actual file download remains `NOT_PERFORMED` in this analysis build.
- Reports unknown codec/resolution/whole-video size rather than inferring them from filename, MIME, player duration, or a single segment.
- Adds evidence-driven issue notes and dependency chains describing which additional observations are needed next.
- Fixes Enter detection in the CMD loop: the prior source compared literal backslash sequences (`\\r`, `\\n`) rather than carriage-return/newline characters. ANSI screen clearing and newline output are also corrected.


## V21 — iterative cross-site validation (not concurrent-analysis architecture)
- The development strategy is one shared analyzer, validated sequentially across sites: A → B → C → further sites. Findings from each site improve the same codebase before the next site's test. No site-specific fork is created unless a genuinely distinct adapter is justified.
- A site is not held as the sole test target until every edge case is solved. Once core observations, major media structure, and known gaps are documented, move to the next site and retain unresolved items as explicit follow-ups.
- This is a validation workflow, not a new concurrent-analysis scheduler or background multi-job system. Existing manual Chrome Beta attach/collect/finalize workflow remains unchanged.
- Manifest validation now separately reports declared segment URLs, observed segment response Content-Length coverage, and the sum of observed segment response lengths. This sum is explicitly not labeled as complete video-file size; partial/range responses and unobserved segments remain limitations.
- Security-header/cookie masking remains outside this version's requested analysis scope.


## V23 actual played-video priority
- Known Plyr `/static/blank.mp4` is retained as `PLAYER_PLACEHOLDER`, never treated as the title video.
- `analysis/player_source_trace.json` connects placeholder evidence to same-player/page/frame media requests and lists player-linked primary media candidates.
- Once a player-linked primary video candidate is identified, detailed in-player ad classification is skipped; raw ad/tab/network events remain preserved.
- `download_test.py` can fetch and concatenate accessible unencrypted HLS VOD segments after resolving a master playlist. It does not send browser cookies or Authorization, bypass DRM, or defeat access controls.
- External website counts use page/frame context rather than CDN resource host; browser-internal pages are reported separately.


## V24 download completion work
- `download_test.py` prioritizes media candidates with CONFIRMED/PROBABLE player relationships and imports `analysis/player_source_trace.json` primary candidates.
- `hls_downloader.py` performs ordinary unencrypted HLS VOD downloads only. It resolves the highest-bandwidth variant, checks `EXT-X-ENDLIST`, downloads optional `EXT-X-MAP` plus all listed segments in order, supports validated byte ranges, and records per-segment results.
- A complete output is written atomically and checked for MPEG-TS sync bytes or fMP4 box signatures. Whole-file playback is still a separate manual verification.
- Encrypted/keyed HLS, live/incomplete playlists, separate audio renditions, DASH assembly, nested master playlists, and access-controlled resources are reported but not bypassed.
- Browser cookies and Authorization are never extracted or sent. No DRM circumvention or retries.
- V24 tests include a local HTTP integration test for master variant selection, segment ordering, encryption refusal, and live-playlist refusal.


## V25 — multi-page title-aware download and shutdown stability
- Download candidates show the event-time source site, page title, source page URL, player association and media host.
- Download mode supports one selected candidate or all eligible observed direct/HLS/other-video candidates in the chosen session, sequentially. Failed candidates do not stop the batch.
- Download output is grouped by site and page title; `download_batch_summary.json` summarizes all attempts.
- HTTP 401/403/429 diagnostics explain possible causes without copying browser credentials or bypassing access controls.
- Shutdown detaches listeners, drains in-flight callbacks while Playwright remains connected, then stops the Playwright transport.
- A batch only covers candidates observed in that analysis session; it does not discover videos on pages that were never visited/played.


## V27 baseline
- Download manager scans all analysis sessions, not only the latest session.
- Candidate provenance includes originating session(s) and source page(s).
- Download CMD transcript prefix is `cmd 다운로드 결과값`; main.py retains
  `cmd 분석 결과값`.
- See `V27_UPDATE_NOTES.txt` for behavior and validation boundaries.


## V28
- Up to eight verified HTTP Range parts for direct downloads; sequential fallback when Range is unavailable.
- Up to eight concurrent segments for unencrypted complete HLS VOD, assembled in playlist order.
- Site protection interstitial indicators are reported, never disabled or bypassed.
