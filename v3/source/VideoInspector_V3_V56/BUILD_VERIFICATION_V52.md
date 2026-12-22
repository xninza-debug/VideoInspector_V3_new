# V52 Build Verification

## Baseline and preservation
- Source baseline: uploaded V51.3.5 archive.
- Existing TVMON analyzer, HLS/DASH downloaders, segment assembler, and HLS TMP recovery modules are retained from V51.3.5.
- MIMITV download implementation was not edited.
- CMD menu route 11 retains the compatibility comment immediately before the actual GOTO line:
  `rem if "%CHOICE%"=="11" goto RECOVER_HLS_TMP`

## Changes
- Menu 51 is relabeled TVMON / AV19 and its page selection accepts hosts containing `tvmon` or `av19`.
- Menu 52 and existing TVMON analyzer remain in place.
- Added regression tests for AV19 page recognition and the exact REM placement.

## Automated checks
- Python compileall: PASS.
- pytest tests/: 129 passed.

## Not verified in this build environment
- Actual AV19 player tab opening and playback in Chrome Beta.
- Actual TVMON or TVROOM segment downloads from the live sites.
- TMP output and final merged file playback on the user's machine.
- 403 causes and whether they have changed.

Automated tests do not establish live-site download success. Existing V51.3.5 download and merge code is preserved, not claimed newly repaired.
