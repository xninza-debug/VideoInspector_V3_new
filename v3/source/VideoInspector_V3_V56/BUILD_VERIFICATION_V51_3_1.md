# Build Verification — V51.3.1

## Source baseline
- `VideoInspector_V3_V51_3_SHARED_MERGE_20261218.zip`
- V51.4 first-recovery archive was not used as the source baseline.

## Changed files
- `02_DOWNLOADER/dash_downloader.py`
- `tests/dash_merge_regression_test.py` (new)
- `VERSION.txt`
- `RELEASE_NOTES_V51_3_1_KO.md`
- `BUILD_VERIFICATION_V51_3_1.md`

## Results
- DASH regression tests: 4 passed.
- V24 HLS integration script: passed (`V24 HLS integration tests OK`).
- Python syntax compilation: passed.

## Not verified
- TVROOM real-site final MP4 playback.
- TVMON HLS merge with its previously observed invalid 65-byte AES-128 key response.
