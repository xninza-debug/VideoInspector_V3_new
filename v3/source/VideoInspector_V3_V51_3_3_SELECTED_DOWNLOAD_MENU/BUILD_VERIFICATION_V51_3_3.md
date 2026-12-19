# Build Verification — V51.3.3

## Changes
- `02_DOWNLOADER/download_test.py`: add `[5] selected-number download` with comma-separated numbers and inclusive ranges. Reject out-of-range and ineligible candidate selections.
- `VIDEO_INSPECTOR_V3.bat`: add one blank line before `[OTHER MODE]`.
- Added focused tests for selected-number download and menu spacing.

## Verification
- Focused tests: selected-number download, menu spacing, episode metadata, DASH merge, segment assembly, V44 episode mapping, and V48 episode identity scripts executed successfully.
- `compileall` completed successfully for all Python modules.
- Real TVMON / MIMITV / TVROOM site verification: not performed.
