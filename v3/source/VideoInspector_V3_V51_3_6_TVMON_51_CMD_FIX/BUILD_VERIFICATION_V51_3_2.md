# Build Verification — V51.3.2

## Baseline
- V51.3.1 DASH merge fix package.

## Changed files
- `02_DOWNLOADER/download_test.py` — preserve episode metadata through candidate normalization.
- `tests/episode_candidate_metadata_test.py` — regression test.
- `VERSION.txt`
- `RELEASE_NOTES_V51_3_2_KO.md`
- `BUILD_VERIFICATION_V51_3_2.md`

## Test evidence
- Focused regression tests: 16 passed (episode metadata preservation, existing episode mapping/identity, and DASH merge regression tests).
- Full project test suite: not run; no full-suite pass is claimed.
- Real-site episode-to-media mapping and final playback: not verified.
