# V45 Build Verification

## Implemented in V45
- Preserved the V43 analyzer and downloader engines in separate modules.
- Added standardized Analyzer RAW index / ANALYSIS / SUMMARY / run manifest without duplicating or moving original lossless RAW files.
- Added an interactive episode-page scan using the existing logged-in Chrome Beta CDP BrowserContext.
- Captured media response candidates per episode page and persisted them to each analysis session.
- Mapped captured media candidates to episode page URLs and exposed an episode selection mode in the downloader (`all`, comma-separated numbers, numeric ranges).
- Added PIA HYBRID merge output: timestamp-sorted combined PIA and V3 FULL events, source counts, linked analyzer sessions, and limitations.
- Kept original PIA and analyzer RAW records unchanged.

## Automated tests
- Python compile checks: PASS.
- Existing V43 regression tests: 71 passed.
- New episode mapping test: PASS.
- New PIA/V3 hybrid merge test: PASS.
- Total: 73 passed.

## Not performed in this build environment
- Windows 10 BAT execution on the user's PC.
- Live Chrome Beta CDP attachment and real episode page scanning.
- Live download verification for mapped episodes.
- Live PIA extension operation in the user's Chrome Beta profile.
- Live-site tests for cokcok33.com, mimitv19.com, TVMON, or AV19.

## Operational requirements
- Episode page scan requires Chrome Beta launched with CDP port 9222.
- User may need to manually start playback on each episode page before pressing Enter.
- An episode is offered as a downloadable episode only when a media candidate was actually observed and mapped to that episode page.
- HYBRID merge is finalized when PIA is stopped. Stop the V3 FULL analyzer first, wait for its report generation to finish, then stop PIA.
- Combined events are timestamp ordered. This is not a claim of one-to-one event identity between extension tab IDs and Playwright page IDs.
