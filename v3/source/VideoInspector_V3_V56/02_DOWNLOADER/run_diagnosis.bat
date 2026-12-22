@echo off
setlocal
cd /d "%~dp0.."
py -3.13 "02_DOWNLOADER\downloadability_diagnosis.py"
pause
