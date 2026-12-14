VideoInspector V3 — Analysis V10

Added to media candidate analysis:
- page_site: the website/page where the player or request was observed.
- media_source_host: the host that served the media candidate (often a CDN).
- player duration: linked native media duration in seconds and mm:ss when available.
- possible-ad review: flags candidates under 2,000,000 bytes and/or linked player duration under 60 seconds.

Important:
- These are review hints, not definitive ad detection.
- Short legitimate clips and small segments can be real content.
- No candidate is deleted, hidden, or excluded based on size or duration. All media candidates remain in media_analysis.json and the reports.
- Duration may be unknown for HLS/DASH segment-only traffic, live streams, DRM, or players that do not expose a native HTML media element.
- The 2 MB threshold is a provisional review threshold and can be adjusted after examining real site results.
- download_test.py is unchanged. Downloader work remains deferred.
