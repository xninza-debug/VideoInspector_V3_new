@echo off
setlocal
set "CHROME_BETA=%ProgramFiles%\Google\Chrome Beta\Application\chrome.exe"
if not exist "%CHROME_BETA%" set "CHROME_BETA=%ProgramFiles(x86)%\Google\Chrome Beta\Application\chrome.exe"
if not exist "%CHROME_BETA%" set "CHROME_BETA=%LOCALAPPDATA%\Google\Chrome Beta\Application\chrome.exe"
if not exist "%CHROME_BETA%" (
 echo [ERROR] Chrome Beta executable was not found.
 pause
 exit /b 1
)
set "PROFILE=%~dp0chrome_beta_profile"
set "PORT=9222"
echo ============================================================
echo VideoInspector V3 - Manual Chrome Beta with CDP
echo ============================================================
echo Executable : %CHROME_BETA%
echo CDP        : http://127.0.0.1:%PORT%
echo Profile    : %PROFILE%
echo.
echo IMPORTANT:
echo - Close ALL Chrome Beta windows before running this file.
echo - Browse to the target site and complete login/bot checks yourself.
echo - Then run: python main.py
echo - VideoInspector only attaches; it will NOT launch or close Chrome.
echo.
netstat -ano | findstr /R /C:":%PORT% .*LISTENING" >nul
if not errorlevel 1 (
 echo [ERROR] Port %PORT% is already listening.
 pause
 exit /b 2
)
start "VideoInspector Chrome Beta" "%CHROME_BETA%" --remote-debugging-port=%PORT% --user-data-dir="%PROFILE%" --no-first-run --no-default-browser-check
echo Chrome Beta launch requested.
echo curl http://127.0.0.1:%PORT%/json/version
exit /b 0
