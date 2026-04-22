# 🚀 Quickstart – Täglicher IT Newsletter

## Automatische Generierung

### Einmalig einrichten:
```bash
# Cron-Job für tägliche Generierung um 8 Uhr
crontab -e
# Füge hinzu:
0 8 * * * /home/ubuntu/daily-it-newsletter/cron/generate_daily.sh
```

### Manuelle Ausführung:
```bash
cd ~/daily-it-newsletter

# Newsletter generieren
python3 scripts/generate_newsletter.py

# Zu GitHub pushen
bash scripts/push_to_github.sh

# E-Mail senden
bash scripts/send_email.sh

# Alles auf einmal:
bash cron/generate_daily.sh
```

## Scripts-Übersicht

| Script | Funktion |
|--------|----------|
| `generate_newsletter.py` | Erstellt Markdown-Newsletter mit Wechselkursen |
| `push_to_github.sh` | Pusht Änderungen zu GitHub |
| `send_email.sh` | Sendet Newsletter per E-Mail |
| `cron/generate_daily.sh` | Kombiniert alle Schritte für Cron |

## Anpassungen

### Weitere Quellen hinzufügen:
Bearbeite `generate_newsletter.py`:
```python
SOURCES = {
    "neue_quelle": "https://beispiel.de/news",
    # ...
}
```

### E-Mail-Empfänger ändern:
Bearbeite `scripts/send_email.sh`:
```bash
-t "deine@email.de"
```

### Wechselkurse erweitern:
In `generate_newsletter.py` die Funktion `get_exchange_rates()` erweitern.

---
*Mr. Crabs 🦀*
