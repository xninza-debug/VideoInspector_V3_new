@echo off
setlocal
cd /d "%~dp0.."
where py >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python launcher not found.
  pause
  exit /b 1
)
py -3.13 "02_DOWNLOADER\download_test.py"
pause
