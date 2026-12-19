@echo off
setlocal
cd /d "%~dp0.."
echo ============================================================
echo PIA HYBRID - Browser Observer + V3 FULL Analyzer
echo ============================================================
echo 1. PIA observer and V3 analyzer open in separate CMD windows.
echo 2. Use the browser normally and play the target video.
echo 3. Stop V3 FULL with Enter first.
echo 4. Then stop PIA with Ctrl+C to finalize the merged timeline.
echo.
start "PIA HYBRID Observer" cmd /k "set PIA_HYBRID=1&& py -3.13 03_PIA\source\server.py"
timeout /t 2 /nobreak >nul
start "PIA HYBRID - V3 FULL Analyzer" cmd /k py -3.13 01_ANALYZER\main.py
