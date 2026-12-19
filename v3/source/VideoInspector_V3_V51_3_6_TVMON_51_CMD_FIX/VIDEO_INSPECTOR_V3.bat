@echo off
setlocal EnableExtensions
cd /d "%~dp0"
:MENU
cls
echo ================================================================
echo                    VIDEO INSPECTOR V3
echo ================================================================
echo [BROWSER]
echo 1. Launch Chrome Beta - V3 dedicated profile / CDP
echo 2. Launch regular Chrome Beta - no CDP
echo.
echo [ANALYSIS MODE]
echo 3. PIA SAFE - browser tab/navigation observer
echo 4. PIA HYBRID - PIA observer + V3 CDP analyzer
echo 5. V3 FULL - existing CDP analyzer
echo.
echo [OTHER MODE]
echo 51. TVMON ONLY - automatic player tab detach
echo 52. TVMON ANALYZER - detached player media analysis
echo.
echo [DOWNLOAD]
echo 6. Download manager
echo.
echo [RESULTS]
echo 7. Results manager
echo 8. Episode page scan (CDP - map each episode to observed media)
echo 9. Re-run analysis for a saved RAW session
echo 10. Site diagnostics (TVMON Player-Media / MVKing HTTP 403)
echo 11. Recover HLS merge from existing TMP files
echo.
echo [SYSTEM]
echo 0. Exit main menu
echo ================================================================
echo.
echo STATUS
curl -s --fail --max-time 2 http://127.0.0.1:9222/json/version | findstr /I "webSocketDebuggerUrl" >nul 2>&1
if errorlevel 1 (echo CDP 9222       : DISCONNECTED) else (echo CDP 9222       : CONNECTED)
curl -s --fail --max-time 2 http://127.0.0.1:8765/health | findstr /I "service status ok" >nul 2>&1
if errorlevel 1 (echo PIA server     : STOPPED) else (echo PIA server     : RUNNING)
echo.
set /p "CHOICE=Select: "
if "%CHOICE%"=="1" goto CHROME_CDP
if "%CHOICE%"=="2" goto CHROME_NORMAL
if "%CHOICE%"=="3" goto PIA_SAFE
if "%CHOICE%"=="4" goto PIA_HYBRID
if "%CHOICE%"=="5" goto ANALYZER
if "%CHOICE%"=="51" goto TVMON_DETACH
if "%CHOICE%"=="52" goto TVMON_ANALYZER
if "%CHOICE%"=="6" goto DOWNLOADER
if "%CHOICE%"=="7" goto RESULTS
if "%CHOICE%"=="8" goto EPISODE_SCAN
if "%CHOICE%"=="9" goto REANALYZE
if "%CHOICE%"=="10" goto SITE_DIAGNOSTICS
if "%CHOICE%"=="11" goto RECOVER_HLS_TMP
if "%CHOICE%"=="0" goto END
goto MENU

:CHROME_CDP
call "start_chrome_beta.bat"
goto MENU

:CHROME_NORMAL
set "CHROME_BETA=%ProgramFiles%\Google\Chrome Beta\Application\chrome.exe"
if not exist "%CHROME_BETA%" set "CHROME_BETA=%ProgramFiles(x86)%\Google\Chrome Beta\Application\chrome.exe"
if not exist "%CHROME_BETA%" set "CHROME_BETA=%LOCALAPPDATA%\Google\Chrome Beta\Application\chrome.exe"
if not exist "%CHROME_BETA%" (echo [ERROR] Chrome Beta not found.& pause& goto MENU)
start "Chrome Beta - Default Profile" "%CHROME_BETA%"
goto MENU

:PIA_SAFE
start "PIA SAFE" cmd /k py -3.13 "03_PIA\source\server.py"
goto MENU

:PIA_HYBRID
call "03_PIA\run_hybrid.bat"
goto MENU

:ANALYZER
start "V3 FULL Analyzer" cmd /k py -3.13 "01_ANALYZER\main.py"
goto MENU

:TVMON_DETACH
rem Launch through a dedicated BAT in a separate persistent CMD window.
start "TVMON Player Detach" /D "%~dp0" "%ComSpec%" /d /k "call 01_ANALYZER\run_tvmon_detach.bat"
goto MENU

:TVMON_ANALYZER
start "TVMON Detached Player Analyzer" cmd /k py -3.13 "01_ANALYZER\tvmon_analyzer.py"
goto MENU

:DOWNLOADER
start "V3 Downloader" cmd /k call "02_DOWNLOADER\run_downloader.bat"
goto MENU

:RESULTS
start "V3 Result Manager" cmd /k py -3.13 "05_RESULT_MANAGER\main.py"
goto MENU

:EPISODE_SCAN
start "V3 Episode Page Scan" cmd /k call "02_DOWNLOADER\run_episode_scan.bat"
goto MENU

:REANALYZE
start "V3 Re-analysis" cmd /k call "01_ANALYZER\run_reanalyze.bat"
goto MENU

:SITE_DIAGNOSTICS
start "V3 Site Diagnostics" cmd /k py -3.13 "01_ANALYZER\site_diagnostics.py"
goto MENU

:RECOVER_HLS_TMP
start "HLS TMP Recovery" cmd /k call "02_DOWNLOADER\run_recover_hls_tmp.bat"
goto MENU

:END
echo Exiting main menu. Chrome Beta is not closed.
exit /b 0
