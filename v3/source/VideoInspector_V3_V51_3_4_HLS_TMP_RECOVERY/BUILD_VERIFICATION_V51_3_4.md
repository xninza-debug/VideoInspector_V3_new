# Build Verification — V51.3.4

## Base
- User-provided source package: `VideoInspector_V3_V51_3_3_SELECTED_DOWNLOAD_MENU(1).zip`
- Preserved V51.3.3 selected-number download menu and menu spacing.

## Changes
- Added `02_DOWNLOADER/recover_hls_tmp.py`.
- Added `02_DOWNLOADER/run_recover_hls_tmp.bat`.
- Added main menu option 11 for recovery of existing HLS TMP segments.
- Added `tests/hls_tmp_recovery_test.py`.

## Automated verification
- `python -m pytest -q tests`: **120 passed**.
- Recovery regression fixture: two existing TS segment files were assembled in manifest order without re-downloading.
- Output MPEG-TS sync-byte validation passed.
- Original TMP segment files remained present after recovery test.

Python `py_compile` across all project Python modules: completed successfully.

## Not verified
- Real TVROOM/TVMON/MIMITV website sessions.
- Actual TVROOM result JSON contents and whether its TMP is complete HLS VOD, encrypted HLS, or another format.
- Actual TVMON candidate discovery timing.
- Actual MIMITV drama episode-to-media mapping.
- Human playback of any recovered video.

## Safety/retention
- Recovery refuses live/incomplete playlists, missing/empty segments, unsupported encryption, and invalid key responses.
- Recovery preserves source TMP files and does not claim human playback verification.
- ZIP excludes `results/`, `downloads/`, `__pycache__/`, and `.pyc`.
