@echo off
setlocal
cd /d "%~dp0"
where gh >nul 2>nul
if errorlevel 1 (
  echo GitHub CLI was not found. Install GitHub CLI and sign in with: gh auth login
  echo Then run this file again.
  pause
  exit /b 1
)
where git >nul 2>nul
if errorlevel 1 (
  echo Git was not found. Install Git, then run this file again.
  pause
  exit /b 1
)
gh auth status >nul 2>nul
if errorlevel 1 (
  echo You need to sign in first. Run: gh auth login
  pause
  exit /b 1
)
for /f "delims=" %%G in ('gh api user --jq .login') do set GH_LOGIN=%%G
for /f "delims=" %%I in ('gh api user --jq .id') do set GH_ID=%%I
if not defined GH_LOGIN (
  echo Could not identify the signed-in GitHub account.
  pause
  exit /b 1
)
if not exist .git git init
git config user.name >nul 2>nul
if errorlevel 1 git config user.name "%GH_LOGIN%"
git config user.email >nul 2>nul
if errorlevel 1 git config user.email "%GH_ID%+%GH_LOGIN%@users.noreply.github.com"
git add .
git diff --cached --quiet
if errorlevel 1 git commit -m "Initial HTML Context Integrity Lab project"
git branch -M main
gh repo create html-context-integrity-lab --private --source . --remote origin --push
if errorlevel 1 (
  echo Publishing failed. Check the message above; no credentials are stored in this project.
  pause
  exit /b 1
)
echo.
echo Project published to a PRIVATE GitHub repository.
pause
