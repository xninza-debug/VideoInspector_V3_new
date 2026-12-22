# V53 Build Verification

## Source baseline
- Uploaded V52 archive, based on V51.3.5.
- Existing analyzer, downloader, PIA, result manager, TVMON 51/52, and HLS TMP recovery modules retained.
- MIMITV downloader implementation retained without modification.
- MIMITV episode metadata/link mapping remains out of scope.

## Launcher changes
- Replaced the BAT menu with `launcher.py`.
- `VIDEO_INSPECTOR_V3.bat` is now a minimal Python 3.13 bootstrap only.
- Existing menu numbers are preserved: 1-11, 51, 52.
- Child programs run in separate Windows console windows.
- `launcher_child.py` records child stdout/stderr, exceptions, and exit code.
- Main menu remains active independently of child process lifetime.
- PIA HYBRID keeps observer-first, analyzer-after-two-seconds ordering.
- Menu 11 maps to the existing HLS TMP recovery module.

## Automated verification
- `compileall`: PASS.
- `pytest tests`: 133 passed.

## Not verified
- Windows 10 native console behavior and CREATE_NEW_CONSOLE.
- Chrome Beta CDP connection on the user's PC.
- Live site analysis/download behavior.
- TVMON/TVROOM TMP merge and final playback.
- Actual stability of all child programs under repeated Ctrl+C and long-running sessions.

Automated tests validate source-level regressions, not live-site download success.
