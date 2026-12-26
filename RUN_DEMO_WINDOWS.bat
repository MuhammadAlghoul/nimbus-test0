@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python 3.10 or newer is required. Install Python, then run this file again.
  pause
  exit /b 1
)
set PYTHONPATH=%CD%\src
if not exist reports mkdir reports
python -m html_context_integrity_lab.cli scan examples\fixtures --json-out reports\sample.json --csv-out reports\findings.csv
if errorlevel 1 (
  echo The scan did not complete successfully.
  pause
  exit /b 1
)
echo.
echo Done. Results are in the reports folder.
pause
