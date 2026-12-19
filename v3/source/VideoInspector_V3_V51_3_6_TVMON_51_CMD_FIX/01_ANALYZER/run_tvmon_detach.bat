@echo off
setlocal EnableExtensions
cd /d "%~dp0\.."
title TVMON Player Detach - Mode 51
echo ============================================================
echo TVMON ONLY - PLAYER TAB DETACH (51)
echo ============================================================
echo Existing Chrome Beta CDP session: http://127.0.0.1:9222
echo This window is separate from the main V3 menu.
echo.
where py >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python launcher (py.exe) was not found.
  echo Install Python 3.13 or repair the Python Launcher.
  goto FINISH
)
py -3.13 -c "import playwright.sync_api" >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Playwright is missing for Python 3.13.
  echo Run INSTALL_DEPENDENCIES.bat from the project root.
  goto FINISH
)
py -3.13 "01_ANALYZER\tvmon_detach.py"
set "RUN_EXIT_CODE=%ERRORLEVEL%"
echo.
echo [TVMON 51] Process finished with exit code %RUN_EXIT_CODE%.
:FINISH
echo.
echo This window is intentionally left open so errors remain visible.
echo Close this window manually after reviewing the message.
pause
exit /b
