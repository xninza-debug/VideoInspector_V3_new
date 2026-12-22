@echo off
setlocal
cd /d "%~dp0"
py -3.13 "launcher.py"
if errorlevel 1 (
  echo [ERROR] VideoInspector V3 launcher exited with an error.
  pause
)
