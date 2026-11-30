# VideoInspector V3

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
