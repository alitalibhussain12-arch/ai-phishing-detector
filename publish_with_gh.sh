#!/bin/bash
# Usage: ./publish_with_gh.sh <github-username> <repo-name>
# Requires: gh CLI installed and authenticated (`gh auth login`)
set -euo pipefail
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <github-username> <repo-name>"
  exit 1
fi
USER="$1"
REPO="$2"

# Ensure clean
git init
git add .
git commit -m "Initial commit: PhishGuard AI v1.0.0" || true
git branch -M main
gh repo create "$USER/$REPO" --public --source=. --remote=origin --push --confirm

echo "Repository https://github.com/$USER/$REPO created and pushed." 
