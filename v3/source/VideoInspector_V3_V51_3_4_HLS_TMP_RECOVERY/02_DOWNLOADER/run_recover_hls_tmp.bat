@echo off
setlocal
cd /d "%~dp0"
py -3.13 "recover_hls_tmp.py"
if errorlevel 1 pause
