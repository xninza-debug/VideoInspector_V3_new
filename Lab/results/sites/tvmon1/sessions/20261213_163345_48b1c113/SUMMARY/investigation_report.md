# Reverse Access Lab 조사 요약

- Lab version: 1.3.0
- Site: tvmon1
- Session: 20261213_163345_48b1c113
- Scenarios: B3
- Modes/controls: M2
- Playback states: UNKNOWN
- Analyzer process states: 
- CDP attach states: 
- Chrome CDP states: 
- Events: 11
- Tests recorded: 1

## Outcome counts
{
  "PRECONDITION_FAILED": 1
}

## Detected changes (not causal conclusions)
[]

## Test outcomes
- FULL_OFF_BASELINE — PRECONDITION_FAILED (OFF verification: N/A)

## 사용자 직접 관찰 기록
자동 수집 데이터와 구분되는 사용자 입력 원문입니다.
- 기록 없음

## Collection Audit
{
  "total_events": 11,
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
  "evidence": {
    "page_dom_or_boundary": false,
    "frames": false,
    "network_requests": false,
    "network_responses": false,
    "request_failures": false,
    "player_state": false,
    "hls_dash_manifest": false,
    "media_segment_or_resource": false,
    "popup_target_lifecycle": false,
    "console_errors": false,
    "request_auth_context": false
  },
  "observed_event_types": [
    "controller_state_applied",
    "observer_initialized",
    "scenario_ended",
    "scenario_started",
    "user_checkpoint"
  ],
  "captured_categories": 0,
  "total_categories": 11,
  "note": "FULL means all listed evidence categories appeared at least once in this session; it does not guarantee complete site-wide or download-ready capture."
}

## Network export
{
  "path": "G:\\Reverse_Access_Lab_v1.4.0\\results\\sites\\tvmon1\\sessions\\20261213_163345_48b1c113\\ANALYSIS\\network_capture.har",
  "entry_count": 0,
  "format": "HAR 1.2",
  "note": "Headers and URLs are retained as raw investigation evidence; review before sharing."
}

## Limitations
- Actual AV19/TVMON site verification must be performed on the user's Windows/Chrome Beta environment.
- A no-CDP control cannot yield CDP-observed events; its observations are user-entered/manual unless an external capture source is supplied.
- HAR is reconstructed from observed request/response metadata; response bodies are not embedded unless separately captured.
- Chrome responsiveness is a best-effort Windows visible-window check and is UNKNOWN where no visible Chrome window exists.