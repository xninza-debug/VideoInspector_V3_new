# VideoInspector V3 — V43

## V26 핵심 변경
- 동일 미디어 URL을 하나의 다운로드 후보로 통합해 원본 사이트/CDN 중복 다운로드를 방지합니다.
- 원본 페이지 사이트와 미디어 서버(CDN)를 별도 표시합니다.
- 실제 영상 제목 메타데이터가 있으면 페이지 제목보다 우선합니다.
- `main.py`, `download_test.py` 실행 화면을 `results/cmd 분석 결과값 YYMMDD_HHMM_사이트명.txt`로 자동 저장합니다.
- 15초 이상 완료되지 않은 네트워크 요청은 `NETWORK_REQUEST_STALLED`로 기록합니다. 이는 트래픽 제한 확정이 아닌 지연 관측입니다.
- 종료 시 `all_headers()` 대신 캐시된 헤더 속성을 사용해 CDP 종료 경합을 줄였습니다.

자세한 변경 사항은 `V26_UPDATE_NOTES.txt`를 참고하세요.

---

# VideoInspector V3

**Current build: V43 — 2026-12-10-adaptive-interference-recovery**

`VERSION.txt` is the authoritative build identifier.

## V43 — Adaptive Interference & Recovery
- Adds a modular `AdaptiveInterferenceEngine` that diagnoses observable player/browser disruption and chooses bounded recovery actions without evading site controls.
- Keeps the original page primary; a previously discovered player iframe remains eligible for a later fallback when disruption is actually observed.
- Reuses a Referer for separate-tab navigation only when that exact value was captured from the browser's own request for the exact target URL; never fabricates one.
- Confirms playback by observed `currentTime` progression and compares original-page versus separate-tab behavior.
- DASH reuses observed non-secret request headers; HLS audio cancellation is propagated correctly and audio assembly is cancellable.
- Separate-tab reports and quality dashboard distinguish a correctly unused fallback from a failed requested fallback.

See `V43_UPDATE_NOTES.txt` for audit findings, implementation scope, tests and limitations.

## V42 — 다운로드 중단·진행 표시·후보 메뉴 정리
- Ctrl+C cooperative cancellation across direct HTTP, HLS, DASH and FFmpeg muxing; bounded network read timeout.
- Live direct-transfer bytes/percentage/speed, plus explicit waiting/merging/verification states.
- `[3]` multi-exclusion selection; excluded candidates are `SKIPPED_BY_USER`, not failures.
- The candidate list returns after each batch; `[Q]` remains the only menu exit.
- `quality_dashboard.html` and `quality_report.json` include batch outcomes and intentional exclusions.

Earlier V8-V13 sections in this document are historical changelog entries, not separate active versions.

Browser Observation & Collection Audit.

## Run
1. Run `start_chrome_beta.bat` and manually open the target page(s) in Chrome Beta.
2. Run `python main.py` to attach the collector to the already-open Chrome Beta session.
3. Play the target media. If the site requires an ad, allow its normal playback/skip flow; do not immediately close newly opened tabs during the initial observation.
4. After the relevant playback transition is observed, press Enter to stop collection.
5. V3 detaches its listeners, flushes raw JSONL, then performs offline analysis and creates HTML/Markdown/JSON reports.

Each run may contain one site or several sites/tabs, depending on the user's test. Use the same site-independent analysis criteria; no fixed three-site sequence is required. Keep the observation bounded to access → start collector → play/ad flow → stop. V3 does not automatically close popups or Chrome tabs.

For a focused session, keep browser activity limited to the page being analyzed. V3 still observes all attached tabs/pages; it does not silently discard events from other tabs.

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
- Session/system JSONL and site/page JSONL use a 600 KiB (614,400 bytes) maximum chunk size by default, rotated only between complete JSONL event lines.
- Page-attributed events are stored once under `sites/<domain>/<page-url-folder>/`; context-free session/system events are stored once in the session root.
- The analyzer recursively reads these authoritative files. No page event is duplicated into the root stream.
- No repeated raw events are dropped, sampled, or aggregated.
- CMD displays live event totals, event rate, accumulated storage, event-type counts, and page-level storage while collection is running.


## V19 update — focused live collection and storage integrity
- The live CMD dashboard displays event totals, event rate, total stored bytes, root/page counts, event-type counts and page-level storage.
- Default event chunking is 600 KiB and preserves complete JSONL lines.
- Each event has one authoritative raw copy. Page events are stored only under the page folder; context-free session/system events remain at the session root.
- The recursive analyzer therefore counts each stored event once rather than counting V18's root copy and page copy twice.


## V20 — evidence-based analysis reporting
- Adds `analysis/analysis_status.json` and extends both `report.md` and `report.html` with raw JSONL file-read coverage, parsed event counts, parse/sequence errors, analysis item status, media file/URL/name/size/MIME/HTTP/player evidence, and follow-up requirements.
- Distinguishes observed metadata and download candidates from an actual completed-file download test. Actual file download remains `NOT_PERFORMED` in this analysis build.
- Reports unknown codec/resolution/whole-video size rather than inferring them from filename, MIME, player duration, or a single segment.
- Adds evidence-driven issue notes and dependency chains describing which additional observations are needed next.
- Fixes Enter detection in the CMD loop: the prior source compared literal backslash sequences (`\\r`, `\\n`) rather than carriage-return/newline characters. ANSI screen clearing and newline output are also corrected.


## V21 — sequential cross-site validation
Use the same project build across sites. Validate site A, record confirmed behavior and gaps, make general improvements, then test the improved build on site B and site C. Do not spend unlimited time perfecting one site before moving on; unresolved site-specific gaps remain documented for later comparison. This is sequential validation, not concurrent analysis scheduling.

For HLS/DASH manifests, analysis reports declared segment URLs and observed response Content-Length coverage/sums when available. These are observed response-size figures, not automatically the complete video file size.


## V22 — cross-site ad/tab, thumbnail and download diagnostics
- Collection remains manual and bounded: open target page(s) first, attach V3, play the target media (including required ad playback), then press Enter to stop. One or multiple sites may be included in a session; no fixed site count is assumed.
- Preserves popup/opener, page-created/closed, focus and document-visibility evidence so foreground/background ad tabs can be distinguished from the originating page where observable. V3 does not auto-close ad tabs.
- Player observations now inventory DOM image/picture, video poster and CSS background-image references, native text tracks/WebVTT references, and visible ad/skip-like UI controls. Bounded WebVTT response text is parsed into cue time ranges and `xywh` sprite coordinates. In-player ad UI and same-player media-source transitions are reported as evidence-based candidates; ad phase is not guessed when evidence is insufficient. Image bytes/crops are not downloaded by the collector.
- Adds `thumbnail_analysis.json`, `tab_ad_flow_analysis.json`, `in_player_ad_analysis.json`, and `download_diagnostics.json`. Download diagnostics state the observed evidence, current verdict, missing evidence, and concrete next checks.
- A discovered media URL or manifest is never described as a completed download. Actual download success requires a separate download test and file integrity/playability validation.
- Supports generic in-player ad observation by retaining media source/state transitions and ad/skip UI hints; it does not click skip buttons or bypass required ads.


## V23: actual player-source tracing
V23 identifies the known Plyr `blank.mp4` initialization asset as `PLAYER_PLACEHOLDER`, preserves it as evidence, and links it to media requests observed in the same player/page/frame. See `analysis/player_source_trace.json` after running analysis. This helps find the real HLS/DASH/media resources instead of selecting the placeholder. It does not claim a stream is downloadable until the separate download test validates it.


## V24 — HLS VOD download validation

V24 focuses on completing the path from player-linked stream identification to
HLS VOD segment acquisition and assembled-file signature checks. See
`V24_UPDATE_NOTES.txt` and `DOWNLOAD_TEST_README.md` for supported cases and
limitations. Live-site download success is not claimed until tested on the
user's Chrome Beta results.


## V26 — duplicate elimination, CMD logs and network-stall diagnostics
Identical media URLs discovered from source-page analysis and CDN/player traces are consolidated into one download candidate. Output folders are attributed to the original source page, while the CDN host remains separate metadata. Explicit video-title metadata is preferred when available. `main.py`, `download_test.py` and `analyze_results.py` automatically save their console output to `results/cmd 분석 결과값 YYMMDD_HHMM_<sites>.txt`. Requests pending for 15 seconds are recorded as `NETWORK_REQUEST_STALLED` without assuming traffic throttling. Cached Playwright headers reduce shutdown protocol races. See `V26_UPDATE_NOTES.txt`.

## V25 — title-aware multi-candidate downloading
After an analysis session, run `python download_test.py`. The menu shows the source site and page title when captured, and offers one-candidate or all-eligible-candidate sequential download. Files are grouped under `downloads/<session>/<site>/<page-title>__NNN/`. See `DOWNLOAD_TEST_README.md` and `V25_UPDATE_NOTES.txt`.


## V27 download manager

`python download_test.py` scans all `results/analysis_*` sessions rather than
only the newest one. Candidates are consolidated by canonical media URL while
retaining source session/page provenance. The selection list shows each
candidate's analysis session and source site. Download output remains under the
originating analysis session. Download command transcripts use the distinct
`cmd 다운로드 결과값 YYMMDD_HHMM_<site>.txt` filename prefix. See
`V27_UPDATE_NOTES.txt` for details and limitations.


## V28
- Up to eight verified HTTP Range parts for direct downloads; sequential fallback when Range is unavailable.
- Up to eight concurrent segments for unencrypted complete HLS VOD, assembled in playlist order.
- Site protection interstitial indicators are reported, never disabled or bypassed.


## V29 — incremental issue review

After `python analyze_results.py <session_directory>`, inspect:
- `analysis/issues/issues.jsonl` — evidence-linked issue records with raw JSONL file and line references.
- `analysis/issues/issues_summary.json` — issue counts and changed/new-file scan statistics.
- `analysis/issues/issue_index.json` — category and severity lookup.
- `analysis/issues/file_inventory.json` — SHA-256 inventory of authoritative JSONL chunks.

Focused review examples:
```bat
python issue_tracker.py results\analysis_YYYYMMDD_HHMMSS_<id> --category HTTP_ACCESS_RESTRICTED
python issue_tracker.py results\analysis_YYYYMMDD_HHMMSS_<id> --severity HIGH
```

Unchanged files reuse their previous issue records; newly added or modified JSONL files are rescanned by the issue detector. The standard analyzer still reads all raw events to regenerate its complete reports. Issue records are pointers to evidence, not root-cause verdicts. Original JSONL files remain unchanged.


## V30 — simplified download selection
`python download_test.py` shows only site, title, and media-server host for each selection item. Technical metadata is stored separately under `downloads/_reports/` as JSON and TXT. Signed query values are redacted in these reports. HLS encryption declarations are diagnosed and recorded, but keys are not retrieved and protected streams are not decrypted or bypassed.

## V31 보호 방식 선행 진단
V31은 다운로드 선택 전에 전체 후보의 보호 방식 사전진단을 수행합니다. 결과는 `downloads/_reports/protection_preflight_*.json` 및 `.txt`에 저장됩니다. HLS KEY 선언과 원본 JSONL의 키/라이선스 이벤트 흔적을 확인하지만, 키 자체를 가져오거나 DRM 라이선스 교환·복호화·접근통제 우회는 하지 않습니다. 직접 미디어 및 DASH는 확인 근거가 부족하면 `UNKNOWN/UNVERIFIED`로 표시합니다.


## V32 — protection discovery vs. media-access evidence
V32는 영상 후보별로 보호 방식 발견과 실제 미디어 데이터 접근 증거를 분리합니다. HLS AES-128(identity KEYFORMAT)은 DRM과 별도로 판정하며, 키 요청과 라이선스 요청도 구분합니다. 매니페스트 응답만 확인된 경우 실제 영상 세그먼트 접근으로 간주하지 않습니다. 직접 미디어 후보도 HTTP 성공과 양수 크기 메타데이터가 모두 확인된 경우에만 응답 메타데이터 확인으로 표시합니다. 실제 다운로드·복호화·재생 검증은 별도 단계이며 사전진단에서는 `NOT_TESTED`입니다. 키/라이선스 페이로드를 읽거나 저장하지 않고, 키 추출·라이선스 교환·복호화·DRM 우회는 수행하지 않습니다.

## V33 — 최종 판정 및 라이선스 신호 귀속 보수화
V33은 V32의 보호 방식 발견과 미디어 응답 증거 분리를 유지하면서, 세션 전체에서 관찰된 라이선스 형태의 요청을 개별 영상 후보에 자동 귀속하지 않습니다. 보고서에는 라이선스 신호의 범위와 후보 연결 여부, DRM 분류, 공식 다운로드 경로 확인 여부, 다운로드 권한 평가 여부 및 최종 판정 이유를 기록합니다. 사전진단만으로 공식 다운로드 허용이나 전체 파일 다운로드 성공을 확정하지 않으며, 이를 `NOT_ESTABLISHED_BY_PREFLIGHT`로 표시합니다. DRM 우회·키 추출·라이선스 교환·복호화는 수행하지 않습니다.


## V35 품질 검증 페이지
분석 실행 후 `quality_dashboard.html`, `quality_verification.html`, `quality_improvements.html`이 분석 결과 폴더에 생성됩니다. 저장된 결과의 정합성을 점검하는 기능이며, 실제 Chrome/사이트 테스트를 대체하지 않습니다. 단독 실행은 `python quality_center.py <분석폴더>` 입니다.

## V36 독립 영상 탭 분석

V36은 수집 중 페이지의 iframe/frame 및 회차 링크 후보를 주기적으로 탐색합니다.

- 영상 후보 iframe은 같은 Chrome Beta BrowserContext의 새 탭에서 자동 열립니다.
- 원본 탭은 이동하거나 닫지 않습니다. Chrome Beta도 종료하지 않습니다.
- 새 탭의 네트워크/프레임/플레이어 정보는 기존 수집기가 관찰합니다.
- 드라마/시리즈 회차 링크는 기본적으로 후보만 수집하며 자동으로 여러 탭을 열지 않습니다.
- 결과는 `separate_tab_analysis.html` 및 `separate_tab_analysis.json`에 요약됩니다.

설정은 `config.json`의 `collection.separate_tab_analysis`에서 변경합니다.
`auto_open_episode_pages`를 켜면 회차 후보도 탭 실행할 수 있으나, 오탐과 탭 증가를 고려해 기본값은 `false`입니다.

주의: iframe을 새 탭으로 직접 여는 동작은 동일 브라우저 세션을 사용하지만 원래 iframe의 Referer 및 부모 페이지와의 postMessage 통신을 그대로 재현하지 않습니다. 따라서 원본에서는 재생되지만 독립 탭에서는 재생되지 않을 수 있으며, 두 결과를 모두 분석 대상으로 보존합니다. 새 탭 열기 성공은 실제 영상 재생 성공과 다릅니다.

## V37 요청 맥락 및 독립 탭 재생 검증

V37은 브라우저가 실제 미디어 요청을 보낼 때 Cookie 존재 여부/이름, Referer, Origin, User-Agent, Accept, Range 및 Sec-Fetch 정보를 기록하고, 별도 다운로드 요청의 헤더 구성과 차이를 진단합니다. Cookie/Authorization 실제 값은 로그나 보고서에 저장하지 않습니다. Cookie 지문은 동일 실행 프로세스 안에서 요청 간 비교할 수 있도록 임시 프로세스 키로 계산합니다.

독립 탭 분석은 접근 가능한 중첩 frame의 DOM도 탐색하고, 새 탭의 video 요소/readyState/currentTime/paused 상태를 관찰하여 OPENED와 PLAYING을 구분합니다. 다운로드 시도 후에는 해당 분석 세션의 품질 보고서를 다시 생성해 실패 결과를 반영합니다.

추가 보고서: `request_context_audit.html`, `download_failure_analysis.html`, `request_context_audit.json`.

참고: 브라우저 쿠키가 관측됐다고 해서 HTTP 403 원인이 쿠키 누락이라고 단정하지 않습니다. 인증정보 값의 추출·재전달이나 접근통제 우회는 수행하지 않으며, 서버가 거부한 실제 이유는 추가 증거가 없으면 미확정으로 표시합니다.

## V38 — multi-path download and evidence-based verification
- HTTP direct files: verified Range probe, up to eight parallel ranges, persistent complete-part reuse across retries/reruns, single-stream `.part` resume where Range is honored, and strict Content-Range/byte-count/assembled-size checks.
- HLS: bounded retries for transient failures, recursive master-playlist resolution (up to five levels), selected separate-audio rendition download, and optional ffmpeg stream-copy mux. Encryption/key signaling remains a hard stop; no key or license requests are made.
- DASH: static MPD `SegmentTemplate` (duration or finite `SegmentTimeline`) and `SegmentList` downloads, per-track assembly, and optional ffmpeg mux for one video/audio pair. Dynamic/live MPD, SegmentBase/index ranges and ContentProtection are not downloaded.
- Candidate request context, request ID and frame provenance are retained. Only observed non-secret Referer/Origin/User-Agent/Accept metadata may be reused; Cookie and Authorization values are never extracted, stored or replayed.
- Separate-tab episode-scan JavaScript syntax is fixed. Per-frame errors are isolated; original Chrome tabs remain open.
- Quality checks no longer treat zero opened tabs or zero playback observations as PASS. Scan errors become FAIL; missing evidence becomes REVIEW.
- Automated tests include local HTTP Range-resume, HLS regression suite, DASH SegmentTemplate download, protection stop, request-context propagation and JavaScript syntax validation.

V38 automated validation: `python -m compileall -q .` and `pytest -q` (33 passed). This does not replace live Windows 10 / Chrome Beta CDP or real-site playback/download verification. See `V38_BUILD_VERIFICATION.txt` for exact boundaries.


## V39 one-pass downloadability diagnosis
Run `run_downloadability_diagnosis.bat` after a Chrome Beta observation session. The tool checks protection first, attempts each eligible candidate once through the existing download engine, validates the result, and writes a combined JSON/TXT verdict report under `results/_reports`.


## V40 AES-128 HLS and player comparison
- HLS `EXT-X-KEY` metadata now retains the resolved KEY URI identity, METHOD, KEYFORMAT, IV, query-presence flag, and per-segment active-key association. Query strings are excluded from analysis reports; a URI fingerprint is retained for matching.
- Browser request/response events add a heuristic key-resource candidate flag. The offline analyzer correlates key events to a manifest-declared KEY URI by scheme/host/path and records request IDs, response status, and observed/not-observed state. It does not capture key response bodies.
- The HLS downloader supports ordinary `METHOD=AES-128` with identity KEYFORMAT when the declared HTTP(S) key endpoint is accessible without browser credentials. Keys remain in memory only; cookies, Authorization headers, license exchange, and DRM bypass are not used.
- Segment IV uses the explicit playlist IV or the HLS media sequence number. Key rotation is handled by applying the active key declaration to each segment. Unsupported encryption methods/KEYFORMATs remain blocked for review.
- Separate audio rendition segments use the same authorized identity AES-128 handling.
- Separate-tab playback polling now emits an original-page versus separate-tab comparison event.
- Output verification remains conservative: successful decryption and MPEG-TS/fMP4 signatures do not by themselves prove complete audio/video tracks or actual playback. FFmpeg/media probing and live playback validation remain separate checks.

See `V40_UPDATE_NOTES.txt` and `V40_BUILD_VERIFICATION.txt`.


## V41 additions

- Adaptive player discovery evidence for nested frames, HTML5 media, player signatures/scripts, Shadow DOM-visible structures, Blob and MediaSource.
- Original-page-first operation; separate-player tabs are a bounded fallback after repeated main-page navigation churn.
- Separate tabs remain in the same attached Chrome Beta BrowserContext and are observed by the existing V3 collectors.
- HLS requests can use browser-managed cookies from the running Chrome Beta context in memory only. Cookie values are not persisted.
- V40 identity AES-128 HLS parsing/decryption is preserved and now receives the same scoped browser-cookie request context.
- Direct MP4/DASH cookie reuse and Authorization-header replay are not implemented in V41. No DRM bypass.
