# Reverse Access Lab Investigation Summary

- Lab version: 1.2.0
- Site: av19t
- Session: 20261213_123149_bd39a5a4
- Scenarios: B2
- Modes/controls: M1
- Playback states: NOT, UNKNOWN
- Analyzer process states: 
- CDP attach states: 
- Chrome CDP states: 
- Events: 102
- Tests recorded: 2

## Outcome counts
{
  "PRECONDITION_FAILED": 2
}

## Detected changes (not causal conclusions)
[]

## Test outcomes
- FULL_ON_BASELINE — PRECONDITION_FAILED (OFF verification: N/A)
- CT09_OFF — PRECONDITION_FAILED (OFF verification: N/A)

## Collection Audit
{
  "total_events": 102,
  "request_count": 16,
  "response_count": 15,
  "request_finished_count": 3,
  "request_failed_count": 13,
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
  "status": "PARTIAL",
  "evidence": {
    "page_dom_or_boundary": true,
    "frames": true,
    "network_requests": true,
    "network_responses": true,
    "request_failures": true,
    "player_state": false,
    "hls_dash_manifest": false,
    "media_segment_or_resource": false,
    "popup_target_lifecycle": false,
    "console_errors": true,
    "request_auth_context": true
  },
  "observed_event_types": [
    "browser_snapshot",
    "console",
    "controller_state_applied",
    "dom_content_loaded",
    "frame_navigated",
    "navigation",
    "observer_initialized",
    "page_load",
    "request",
    "request_failed",
    "request_finished",
    "response",
    "scenario_ended",
    "scenario_started",
    "system_metrics",
    "user_checkpoint"
  ],
  "captured_categories": 7,
  "total_categories": 11,
  "note": "FULL means all listed evidence categories appeared at least once in this session; it does not guarantee complete site-wide or download-ready capture."
}

## Network export
{
  "path": "G:\\Reverse_Access_Lab_v1.2.0\\results\\sites\\av19t\\sessions\\20261213_123149_bd39a5a4\\ANALYSIS\\network_capture.har",
  "entry_count": 16,
  "format": "HAR 1.2",
  "note": "Headers and URLs are retained as raw investigation evidence; review before sharing."
}

## Limitations
- Actual AV19/TVMON site verification must be performed on the user's Windows/Chrome Beta environment.
- A no-CDP control cannot yield CDP-observed events; its observations are user-entered/manual unless an external capture source is supplied.
- HAR is reconstructed from observed request/response metadata; response bodies are not embedded unless separately captured.
- Chrome responsiveness is a best-effort Windows visible-window check and is UNKNOWN where no visible Chrome window exists.