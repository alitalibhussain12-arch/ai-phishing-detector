#!/bin/bash
# Usage: ./publish_with_api.sh <github-username> <repo-name>
# Requires: curl and GITHUB_TOKEN env var set with repo scope
set -euo pipefail
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <github-username> <repo-name>"
  exit 1
fi
if [ -z "${GITHUB_TOKEN:-}" ]; then
  echo "Please export GITHUB_TOKEN with a personal access token that has 'repo' scope."
  exit 2
fi
USER="$1"
REPO="$2"

echo "Creating repository via GitHub API..."
curl -s -H "Authorization: token $GITHUB_TOKEN" \
  -d "{\"name\": \"$REPO\", \"private\": false}" https://api.github.com/user/repos

# Initialize and push
git init
git add .
git commit -m "Initial commit: PhishGuard AI v1.0.0" || true
git branch -M main
git remote add origin "https://github.com/$USER/$REPO.git"
git push -u origin main

echo "Repository https://github.com/$USER/$REPO created and pushed." 
