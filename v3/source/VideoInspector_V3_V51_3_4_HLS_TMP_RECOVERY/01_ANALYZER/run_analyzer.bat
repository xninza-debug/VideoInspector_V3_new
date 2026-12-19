@echo off
setlocal
cd /d "%~dp0.."
where py >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python launcher not found.
  pause
  exit /b 1
)
py -3.13 -c "import playwright" >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Playwright is missing. Run INSTALL_DEPENDENCIES.bat first.
  pause
  exit /b 2
)
py -3.13 "01_ANALYZER\main.py"
