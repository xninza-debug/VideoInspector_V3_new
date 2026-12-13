# Reverse Access Lab Investigation Summary

- Lab version: 1.2.0
- Site: tvmon1
- Session: 20261213_152615_85e39191
- Scenarios: B4
- Modes/controls: C1
- Playback states: UNKNOWN
- Analyzer process states: NOT_RUNNING
- CDP attach states: NOT_ATTACHED
- Chrome CDP states: ENABLED
- Events: 1
- Tests recorded: 1

## Outcome counts
{
  "PRECONDITION_FAILED": 1
}

## Detected changes (not causal conclusions)
[]

## Test outcomes
- None — PRECONDITION_FAILED (OFF verification: N/A)

## Collection Audit
{
  "total_events": 1,
  "request_count": 0,
  "response_count": 0,
  "request_finished_count": 0,
  "request_failed_count": 0,
  "manifest_request_count": 0,
  "manifest_response_count": 0,
  "media_resource_request_count": 0,
  "popup_count": 0,
  "page_error_count": 0,
  "lab_error_count": 0,
  "request_without_response_estimate": 0,
  "capture_gaps_and_uncertainties": [
    "No HLS/DASH manifest response was captured; this may mean none was requested or CT10 was not enabled.",
    "No page errors were observed; absence is not proof that no page-side issue occurred."
  ]
}

## Capability assessment
{
  "status": "UNKNOWN",
  "note": "Manual control; no attached observation source."
}

## Network export
{
  "path": "G:\\Reverse_Access_Lab_v1.2.0\\results\\sites\\tvmon1\\sessions\\20261213_152615_85e39191\\ANALYSIS\\network_capture.har",
  "entry_count": 0,
  "format": "HAR 1.2",
  "note": "Headers and URLs are retained as raw investigation evidence; review before sharing."
}

## Limitations
- Actual AV19/TVMON site verification must be performed on the user's Windows/Chrome Beta environment.
- A no-CDP control cannot yield CDP-observed events; its observations are user-entered/manual unless an external capture source is supplied.
- HAR is reconstructed from observed request/response metadata; response bodies are not embedded unless separately captured.
- Chrome responsiveness is a best-effort Windows visible-window check and is UNKNOWN where no visible Chrome window exists.