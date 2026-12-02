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
```

The manifest tests use synthetic offline fixtures. They do not access external sites or download media.
