@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher was not found.
  pause
  exit /b 1
)
py -3 source\server.py
pause
