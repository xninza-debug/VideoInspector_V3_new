@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
python downloadability_diagnosis.py
set "RC=%ERRORLEVEL%"
echo.
if "%RC%"=="0" (echo Diagnosis complete: at least one validated download.) else (echo Diagnosis complete: review the V39 report.)
pause
exit /b %RC%
