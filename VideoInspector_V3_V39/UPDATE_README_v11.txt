VideoInspector V3 — Analysis V11

V11 is an analysis-only update. download_test.py is preserved unchanged.

1. Resource inventory
- Adds analysis/resource_inventory.json.
- Indexes every observed NETWORK_REQUEST and response-only NETWORK_RESPONSE resource.
- Separates media candidates from images, subtitles, fonts, stylesheets, scripts, text, JSON/API and unknown resources.
- Does not discard or suppress raw events. The original events_*.jsonl files remain the source of truth.

2. Safer media classification
- Explicit image/font/subtitle/CSS/script types take precedence over generic range, size, or browser-media hints.
- HLS/DASH manifests and media segments have separate categories.
- A .ts/.m4s segment is not treated as a standalone short advertisement just because its byte size is small.

3. Player association and duration semantics
- Weak page-only/temporal matches are no longer attached as confident player relations.
- Playback duration is now explicitly named player_context_duration_seconds / player_context_duration_display.
- The report states that this is the linked player's duration, not the duration of each individual network file or segment.
- Preview-role players are excluded from short-player ad-review hints.

4. Ad review
- Size/duration hints are applied only to plausible media payload categories, not subtitles, images, fonts, stylesheets, scripts, manifests or ordinary segments.
- The heuristic remains non-destructive and is not a definitive advertisement detector.
- Small legitimate videos and media payloads can still be flagged for review.

5. Files
- Added analysis/resource_inventory.json to each analysis output.
- Updated summary.json and report.md with resource inventory totals and category counts.

Validation
- Python compilation passed.
- smoke_test.py passed.
- shutdown_callback_test.py passed.
- analysis_coverage_test.py passed.
- analysis_classification_test.py passed.

No live target-site browser replay was performed during this code update. The next run on av19t.com and mvking19.org is still required to validate runtime collection and real player/resource relationships.


## V13 update
- Network events preserve explicit event-time page URL/title/site/frame context.
- Historical media relations use the request/response event context instead of the later state of the same page ID.
- Media reports display observed file size directly below the filename.
- `download_test.py` is unchanged.
