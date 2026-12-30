#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 -m unittest -v
python3 analyze.py
if ! command -v gh >/dev/null; then
  echo 'Install GitHub CLI from https://cli.github.com/ or run brew install gh and retry.'
  exit 1
fi
gh auth status >/dev/null 2>&1 || gh auth login --web --git-protocol https
owner=$(gh api user --jq .login)
id=$(gh api user --jq .id)
if [ ! -d .git ]; then git init -b main; fi
if git remote get-url origin >/dev/null 2>&1; then
  echo 'Existing origin found. Stopping to avoid sending to an unintended repository.'
  exit 1
fi
git add README.md analyze.py verify_pdf.py learn.py test_analysis.py data/handovers.csv data/rsrp.csv results/metrics.csv results/coverage.svg .gitignore Publish.command
git diff --cached --stat
echo "Create a PRIVATE repository at github.com/$owner/ntc-drive-test with the staged files?"
read -r -p 'Type publish to continue: ' answer
[ "$answer" = publish ] || exit 0
if ! git diff --cached --quiet; then
  git -c user.name="$owner" -c user.email="${id}+${owner}@users.noreply.github.com" commit -m 'Reproduce two Kathmandu drive-test metrics with an AI-assisted Python lab'
fi
gh repo create "$owner/ntc-drive-test" --private --source=. --remote=origin
git -c credential.helper= -c credential.helper="!gh auth git-credential" push -u origin main
