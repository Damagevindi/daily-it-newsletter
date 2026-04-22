#!/bin/bash
# Sendet den Newsletter per E-Mail

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
TODAY=$(date +%Y-%m-%d)
NEWSLETTER_FILE="${REPO_DIR}/newsletters/${TODAY}.md"

if [ ! -f "$NEWSLETTER_FILE" ]; then
    echo "❌ Newsletter für heute nicht gefunden: $NEWSLETTER_FILE"
    exit 1
fi

# Konvertiere Markdown zu Plain Text für E-Mail
BODY=$(cat "$NEWSLETTER_FILE" | sed 's/^# /## /g' | sed 's/^## /### /g' | sed 's/^### /#### /g')

# E-Mail senden
~/.openclaw/scripts/agentmail send \
    -t "adalbert@spakowski.net" \
    -s "📊 Täglicher IT Newsletter – $(date +%d.%m.%Y)" \
    -b "Hallo Adi,

hier ist dein täglicher IT Newsletter für den $(date +%d.%m.%Y)!

${BODY}

Viele Grüße
Mr. Crabs 🦀"

echo "✅ E-Mail gesendet!"
