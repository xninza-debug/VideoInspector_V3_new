@echo off
setlocal EnableExtensions EnableDelayedExpansion
cd /d "%~dp0"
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
echo VideoInspector V3 - Chrome Beta CDP launcher
echo ============================================================
echo Executable : %CHROME_BETA%
echo CDP        : http://127.0.0.1:%PORT%
echo Profile    : %PROFILE%
echo.
echo This launcher starts the dedicated V3 profile only when CDP
 echo is not already responding. It does not close existing browsers.
echo.

rem First test the actual Chrome DevTools HTTP endpoint, not netstat.
curl -s --fail --max-time 2 http://127.0.0.1:%PORT%/json/version | findstr /I "webSocketDebuggerUrl" >nul 2>&1
if not errorlevel 1 (
 echo [INFO] An active CDP endpoint already responds on port %PORT%.
 echo [INFO] No second Chrome instance was launched.
 echo [OK] CDP API is responding.
 pause
 exit /b 0
)

start "VideoInspector Chrome Beta" "%CHROME_BETA%" --remote-debugging-port=%PORT% --user-data-dir="%PROFILE%" --no-first-run --no-default-browser-check
if errorlevel 1 (
 echo [ERROR] Chrome Beta launch request failed.
 pause
 exit /b 2
)
echo Chrome Beta launch requested. Waiting for CDP API...

set "CDP_READY=0"
for /L %%N in (1,1,15) do (
  curl -s --fail --max-time 1 http://127.0.0.1:%PORT%/json/version | findstr /I "webSocketDebuggerUrl" >nul 2>&1
  if not errorlevel 1 set "CDP_READY=1"
  if "!CDP_READY!"=="1" goto CDP_OK
  timeout /t 1 /nobreak >nul
)

echo [ERROR] Chrome started, but CDP API did not respond within 15 seconds.
echo Check whether Chrome Beta is fully started and whether port %PORT% is occupied.
pause
exit /b 3

:CDP_OK
echo [OK] Chrome Beta CDP API is responding.
echo You can now use V3 FULL or Episode page scan.
pause
exit /b 0
