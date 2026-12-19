# V44 Build Verification

## Source inputs
- `VideoInspector_V3_V43(1).zip`
- `PIA_Access_Controller_v0_1(1).zip`

## Structural changes
- Split V43 analyzer entrypoint and analyzer-specific modules into `01_ANALYZER`.
- Split download engine modules into `02_DOWNLOADER`.
- Put common logging, quality, request-context, and project-path helpers in `04_SHARED/python`.
- Added PIA extension/server under `03_PIA`.
- Added separate result manager and root BAT menu.
- Corrected project-root resolution for analyzer and downloader after module relocation.
- Downloader invocations now create per-run `RAW`, `ANALYSIS`, and `SUMMARY` folders under `results/DOWNLOADER`.
- PIA invocations now create per-run `RAW`, `ANALYSIS`, and `SUMMARY` folders under `results/PIA`.
- Added episode candidate catalog extraction from the existing `EPISODE_LINK_CANDIDATE` analysis report.

## Tests performed in this build environment
- Python compileall: PASS
- V43 regression suite, adapted for new module paths: 71 passed
- PIA local server smoke test: PASS (health endpoint, POST event, RAW event write, ANALYSIS and SUMMARY output)
- Downloader module import and shared path resolution: PASS

## Not performed
- Windows 10 BAT execution on user's machine.
- Chrome Beta extension installation/operation in user's profiles.
- Live CDP collection against any site.
- Live downloads from cokcok33.com or mimitv19.com.
- TVMON / AV19 site validation.
- Full episode-by-episode media resolution and download queue.

## Important feature status
- Existing V43 download engine was moved, not rewritten.
- Episode candidate catalog is a first-stage index only. `EPISODE_LINK_CANDIDATE` URLs are episode-page candidates, not confirmed media URLs. Each episode page still needs its own analysis and media-candidate mapping before it can safely enter a download queue.
- PIA SAFE observes tabs/navigation/frames through the extension. It does not inspect all player internals or bypass access controls/DRM.
- PIA HYBRID starts PIA observation and V3 CDP analyzer in separate windows; it is an integration mode, not proof that all browser observations are merged into a single event stream.
