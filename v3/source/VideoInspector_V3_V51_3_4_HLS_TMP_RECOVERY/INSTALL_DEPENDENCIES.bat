@echo off
setlocal
cd /d "%~dp0"
py -3.13 -m pip install --upgrade pip
if errorlevel 1 goto FAIL
py -3.13 -m pip install -r requirements.txt
if errorlevel 1 goto FAIL
echo Dependencies installed.
pause
exit /b 0
:FAIL
echo Dependency installation failed. Check Python 3.13 and network access.
pause
exit /b 1
