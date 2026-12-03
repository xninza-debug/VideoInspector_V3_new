# VideoInspector V3

**Current build: V19 — `2026-12-03-live-collection-600kb-v19`**

`VERSION.txt` is the authoritative build identifier. Earlier V8-V13 sections in this document are historical changelog entries, not separate active versions.

Browser Observation & Collection Audit.

## Run
1. Run `start_chrome_beta.bat` (Chrome Beta opens with its configured start page).
2. Run `python main.py` to attach the collector.
3. After collection starts, navigate to the target page or refresh it so initial navigation/network events are observed.
4. Play the target media and let the required observation complete.
5. Press Enter to stop.
6. V3 finalizes raw evidence and automatically creates offline analysis and HTML/Markdown reports.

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
