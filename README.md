# Linux Server Monitor

Ein leichtgewichtiges Monitoring-Projekt für Linux-Server (Ubuntu), umgesetzt mit Python, SQLite, Nginx und Cron.

## Was das Projekt macht
- **Systemdaten erfassen (`collect.py`):** Liest CPU-Last (1m), RAM-Auslastung, Festplattenbelegung und den Status von `nginx` direkt aus Linux aus.
- **Speichern mit SQL (`monitor.db`):** Schreibt jede Messung in eine SQLite-Datenbank.
- **Web-Dashboard (`render.py`):** Liest die letzten 10 Messungen per SQL aus und erzeugt eine HTML-Statusseite für Nginx.
- **Automatisierung (`cron`):** Führt Messung und Update jede Minute automatisch aus.

## Technologien
Linux (Ubuntu) · Python 3 · SQLite / SQL · Nginx · Cron · SSH
