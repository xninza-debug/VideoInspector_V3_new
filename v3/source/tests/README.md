# VideoInspector V3 tests

Run all tests from the project root on Windows:

```bat
python -m py_compile main.py browser_manager.py analyze_results.py manifest_analysis.py collectors\*.py tests\*.py
python tests\smoke_test.py
python tests\shutdown_callback_test.py
python tests\analysis_coverage_test.py
python tests\analysis_classification_test.py
python tests\manifest_analysis_test.py
python tests\manifest_validation_test.py
python tests\analysis_status_test.py
python tests\enter_key_test.py
```

The manifest tests use synthetic offline fixtures. They do not access external sites or download media.

- `python tests/v23_placeholder_trace_test.py`: known Plyr blank placeholder must not be treated as title video.
- `python tests/v23_hls_download_test.py`: local fixture validates HLS master resolution and segment concatenation.


V26 tests:
- `v26_dedup_source_site_test.py`: identical media URL consolidation and source-site attribution.
- `v26_command_log_test.py`: automatic results CMD transcript capture and site naming.


V28 adds a local HTTP Range test for eight-way direct downloads and a protection-interstitial diagnostic test.
