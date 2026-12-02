# VideoInspector V3

**Current build: V16 — `2026-12-02-stream-validation-foundation-v16`**

`VERSION.txt` is the authoritative build identifier. Earlier V8-V13 sections in this document are historical changelog entries, not separate active versions.

Browser Observation & Collection Audit.

## Run
1. Run `start_chrome_beta.bat`.
2. Open the target site in that Chrome Beta window.
3. Run `python main.py` **once for the whole analysis session**.
4. Use any number of observed tabs/windows/sites during that session.
5. Press Enter to stop.
6. V3 automatically creates an offline analysis and HTML/Markdown report.

Chrome Beta is never closed by VideoInspector. Results are written under `results/`.

## Raw evidence
All raw observed events are preserved in JSONL. Repeated requests are never suppressed or replaced. Large JSONL output is chunked only for storage; chunks retain globally continuous event sequence numbers and never split an event.

## Offline analysis
The analyzer is also available manually:
```bat
python analyze_results.py results\analysis_YYYYMMDD_HHMMSS_<id>
```

The analysis includes media classification/patterns, player observations, request↔player relationships with confidence, page/frame/popup relationships, navigation/redirect evidence, collection audit, timeline, and human-readable reports.


### Raw event chunking
- Session raw JSONL files are rotated at 128 KiB (131,072 bytes) maximum, at event boundaries.
- Per-site raw JSONL files under `sites/<domain>/` use the same 128 KiB chunk limit.
- No repeated raw events are dropped, sampled, or aggregated.
- Analysis reads the session chunk files; per-site chunks are retained as an additional organized view.


## V3 update — player / multi-tab observation

This build adds:
- DOM, JavaScript-global and script-URL player signatures, including Fluid Player.
- Native media geometry, ancestor context, poster and a conservative media-role hint
  (`AD_VIDEO`, `PREVIEW`, `MAIN_VIDEO_CANDIDATE`, `UNKNOWN`).
- Per-page `document.visibilityState` and `document.hasFocus()` transition events.
  These indicate foreground/background visibility; they are not a guarantee that
  every operating-system/browser focus transition is observable.
- Request/response/finished/failed correlation with duration and response range metadata.
- Offline media classification using MIME, browser resource type, range metadata,
  URL patterns and media extensions, including extensionless `.vid` media.
- Explicit collector shutdown and data-flush progress in the console.

Media-role values are evidence-based hints, not definitive judgments. A test run is
still required to verify behavior on the user's Chrome Beta and target sites.

## Run tests

```bat
python tests\smoke_test.py
```

## Run offline analysis

```bat
python analyze_results.py results\analysis_YYYYMMDD_HHMMSS_<id>
```


## Windows setup

1. Install Python 3.11 or newer.
2. In this folder, run:

```bat
python -m pip install -r requirements.txt
```

3. Close all Chrome Beta processes and run `start_chrome_beta.bat`.
4. Open the target sites and complete any login or human verification manually.
5. Run `python main.py`.
6. Press Enter in the VideoInspector console to stop collection. Chrome Beta is left running.


## V9 analysis-focused update (2026-12-01)

This update does not change `download_test.py` or add download behavior.

Analysis improvements:
- Player/media scanning now traverses accessible **open Shadow DOM** roots as well as the ordinary document tree.
- Native audio/video observations include child `<source>` entries, raw `src` attribute, `currentSrc`, `srcObject` presence/type, and Encrypted Media Extensions (`mediaKeys`) presence.
- Synthetic player IDs include the media element index so sibling video/audio elements with identical tags/classes are not automatically collapsed into one ID.
- Media-like response events without a matching request ID are retained as response-only candidates instead of being silently omitted.
- Request/player relationship evidence lists only the page/frame/time signals that actually matched.
- The analyzer no longer truncates the `media_analysis.json` candidate list at 5,000 entries.
- Collection audit flags unresolved requests and unmatched responses. `GOOD` is explicitly limited to basic event-stream integrity and is not a claim that every media source was observable.

Additional tests:
```bat
python tests\analysis_coverage_test.py
```

Known observability limits (not claimed as solved):
- Closed Shadow DOM is not inspectable from page JavaScript.
- Service-worker and dedicated/shared-worker network activity may not be fully represented by page-level Playwright events.
- WebSocket frame payloads, WebRTC media, DRM-protected playback, native browser pipelines, and canvas/WebGL rendering need separate instrumentation and are not fully decoded by this build.
- Player-family signatures are evidence, not proof of the actual playback implementation.
- A `GOOD` collection audit does not prove a complete site analysis. Target-site validation is still required.


## V10 update — site attribution, playback duration, possible-ad review

Each media candidate now records:
- `page_site`: the page/site where the media request and player were observed.
- `media_source_host`: the host serving the candidate, which may be a CDN or a different domain.
- Linked native-player duration, in seconds and `mm:ss`, when available.
- A non-destructive possible-ad review hint for files under 2 MB and/or linked player durations under 60 seconds.

These size/duration rules are only review hints. They do not prove that a file is an advertisement. Small HLS/DASH segments and short legitimate videos are retained. **All candidates are collected and kept; no candidate is excluded based on size or duration.** Duration may be unknown for live, DRM, segment-only, or non-native player paths.

## V11 update — complete resource inventory and safer classification

V11 keeps raw event collection lossless and adds a separate classification index:
- `analysis/resource_inventory.json` lists observed request/response resources, including non-media resources.
- Categories distinguish media files/data, HLS/DASH manifests, media segments, images, subtitles, fonts, stylesheets, scripts, text, JSON/API and unknown resources.
- Explicit auxiliary MIME types, extensions and browser resource types take precedence over generic range/size/media hints. This prevents ordinary fonts, subtitles, images and CSS from being promoted to video candidates.
- Player duration is explicitly labelled `player_context_duration_*`. It describes the linked player element, not the duration of each network file or segment.
- Weak player associations are not promoted to confident relations. Preview-role players are excluded from short-duration ad review.
- Possible-ad review is limited to plausible media payloads; manifests, ordinary segments, subtitles, images, fonts and scripts are not flagged just because they are small.

The inventory is an analysis index, not a replacement for raw logs. All observed raw JSONL events are preserved. These changes do not download or discard any resource.

Run the added regression test:
```bat
python tests\analysis_classification_test.py
```

## V12 update — event-time page/resource context

V12 adds context that is useful for later media-to-page identification without changing raw collection:
- Network events retain `page_title` alongside `page_url` when the page is observable at event time.
- Resource inventory records `file_name`, derived from the URL path or `Content-Disposition` when available.
- Media candidates record `resource_file_name` and `site_relation.page_title`, `page_url`, `page_site`, and `media_source_host`.
- The HTML/Markdown reports display the resource filename and the page title next to the related media candidate.
- Filename/title fields are evidence/context only; missing values remain `UNKNOWN` and are never guessed.

This does not merge unrelated resources merely because they share a filename or title. The existing page/frame/time/player correlation rules remain authoritative.


## V13 update
- Network events preserve explicit event-time page URL/title/site/frame context.
- Historical media relations use the request/response event context instead of the later state of the same page ID.
- Media reports display observed file size directly below the filename.
- `download_test.py` is unchanged.


## V14 current-build notes

V14 is an analysis-integrity release. It keeps the V13 event-time context fix and extends the same rule to the complete resource inventory, including response-only resources. Historical network resources are never re-attributed from the later mutable state of the same `page_id`. Resource inventory and media analysis expose consistent event-time page/frame context and file-size fields. `download_test.py` is intentionally unchanged.


## V15 추가 기능

- HLS/DASH Manifest 응답 본문을 선택적으로 수집하고 오프라인 분석합니다.
- 분석 결과는 `results/<session>/download/download_manifest.json`에 저장됩니다.
- 이 JSON은 향후 별도 `v3download.py`가 사용할 구조화 입력이며, V15 자체는 다운로드를 실행하지 않습니다.
- DRM 또는 접근통제 우회 기능은 제공하지 않습니다. 자세한 내용은 `V15_UPDATE_NOTES.txt`를 참고하세요.


## V16 — stream validation foundation

V16 preserves the V15 collection/shutdown design and adds evidence-based analysis of HLS/DASH resources. It correlates manifest-declared child playlists and segments with browser-observed requests/responses, records HTTP status and response metadata, and links a manifest to a Player only when page/frame/time evidence is sufficiently strong.

Each analyzed session now includes:
- `download/download_manifest.json` — downloader-oriented stream structure and per-resource evidence.
- `download/stream_relationships.json` — page, Player, Manifest and child-resource relationships.
- `download/validation_report.json` — validation status summaries.

Important: V16 does not capture media segment bodies, so response MIME/HTTP metadata is not byte-signature verification. `MEDIA_MIME_SUPPORTED_NOT_BYTE_VERIFIED` must not be treated as a confirmed playable segment. It does not perform downloads or DRM/access-control bypass. Public-GitHub token/cookie/header masking is intentionally deferred to a later version, as requested. See `V16_UPDATE_NOTES.txt`.
