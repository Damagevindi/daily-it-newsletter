#!/bin/bash
# Push den Newsletter zu GitHub

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"

cd "$REPO_DIR"

# GitHub Token laden
if [ -f ~/.github_token ]; then
    GITHUB_TOKEN=$(cat ~/.github_token)
else
    echo "❌ Kein GitHub Token gefunden in ~/.github_token"
    exit 1
fi

# Remote URL mit Token setzen
git remote set-url origin "https://Damagevindi:${GITHUB_TOKEN}@github.com/Damagevindi/daily-it-newsletter.git"

# Änderungen commiten
TODAY=$(date +%Y-%m-%d)
git add .

if git diff --cached --quiet; then
    echo "ℹ️  Keine Änderungen zum Commiten"
else
    git commit -m "Newsletter ${TODAY}: Neue Ausgabe"
    echo "✅ Commit erstellt"
fi

# Push
git push origin main

echo "✅ Erfolgreich zu GitHub gepusht!"
echo "🔗 https://github.com/Damagevindi/daily-it-newsletter"
