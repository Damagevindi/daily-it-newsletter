#!/bin/bash
# Cron-Job für tägliche Newsletter-Generierung
# Füge diesen Job hinzu: 0 8 * * * /pfad/zu/daily-it-newsletter/cron/generate_daily.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
LOG_FILE="${REPO_DIR}/cron/newsletter.log"

exec 1> >(tee -a "$LOG_FILE")
exec 2>&1

echo "=== Newsletter Generierung $(date) ==="

# Newsletter generieren
cd "$REPO_DIR"
python3 scripts/generate_newsletter.py

# Zu GitHub pushen
bash scripts/push_to_github.sh

# E-Mail senden
bash scripts/send_email.sh

echo "=== Fertig $(date) ==="
echo ""
