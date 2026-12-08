@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title TVMON Diagnostic V2.9.6
if not exist "tvmon_test_results" mkdir "tvmon_test_results"
echo ============================================================
echo TVMON DIAGNOSTIC V2.9.6
echo Live output: ON
echo Results folder: %CD%\tvmon_test_results
echo ============================================================
echo.
where py >nul 2>nul
if not errorlevel 1 (
    py -3 -u console_runner.py tvmon_test_v2_9.py
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo [ERROR] Python was not found. Install Python 3.10 or later.
        echo [ERROR] Python was not found.>>"tvmon_test_results\launcher_error.txt"
        set "RC=9009"
        goto finish
    )
    python -u console_runner.py tvmon_test_v2_9.py
)
set "RC=%ERRORLEVEL%"
:finish
echo.
echo [EXIT_CODE] %RC%
echo [RESULTS] %CD%\tvmon_test_results
echo [INFO] Full launcher transcript is saved in tvmon_test_results.
echo.
pause
exit /b %RC%
