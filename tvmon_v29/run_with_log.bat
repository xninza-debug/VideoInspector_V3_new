@echo off
setlocal EnableExtensions
cd /d "%~dp0"
if "%~1"=="" (
    echo Usage: drag a Python .py file onto run_with_log.bat
    pause
    exit /b 2
)
if not exist "tvmon_test_results" mkdir "tvmon_test_results"
where py >nul 2>nul
if not errorlevel 1 (
    py -3 -u console_runner.py "%~1"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo [ERROR] Python was not found.
        pause
        exit /b 9009
    )
    python -u console_runner.py "%~1"
)
set "RC=%ERRORLEVEL%"
echo [EXIT_CODE] %RC%
pause
exit /b %RC%
