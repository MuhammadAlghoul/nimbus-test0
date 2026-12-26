#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
command -v git >/dev/null 2>&1 || { echo "Git is required." >&2; exit 1; }
command -v gh >/dev/null 2>&1 || { echo "GitHub CLI is required. Install it and run: gh auth login" >&2; exit 1; }
gh auth status >/dev/null
GH_LOGIN="$(gh api user --jq .login)"
GH_ID="$(gh api user --jq .id)"
git init
if ! git config user.name >/dev/null 2>&1; then git config user.name "$GH_LOGIN"; fi
if ! git config user.email >/dev/null 2>&1; then git config user.email "${GH_ID}+${GH_LOGIN}@users.noreply.github.com"; fi
git add .
if ! git diff --cached --quiet; then
  git commit -m "Initial HTML Context Integrity Lab project"
fi
git branch -M main
gh repo create html-context-integrity-lab --private --source . --remote origin --push
