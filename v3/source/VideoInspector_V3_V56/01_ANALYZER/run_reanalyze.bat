@echo off
setlocal
cd /d "%~dp0\.."
py -3.13 "01_ANALYZER\reanalyze.py"
