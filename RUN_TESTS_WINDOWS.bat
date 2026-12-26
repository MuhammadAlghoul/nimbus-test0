@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python 3.10 or newer is required.
  pause
  exit /b 1
)
set PYTHONPATH=%CD%\src
python -m unittest discover -s tests -v
set RESULT=%ERRORLEVEL%
echo.
if not "%RESULT%"=="0" echo Some tests failed.
if "%RESULT%"=="0" echo All tests passed.
pause
exit /b %RESULT%
