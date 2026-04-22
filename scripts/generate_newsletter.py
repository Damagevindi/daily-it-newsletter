#!/usr/bin/env python3
"""
Täglicher IT Newsletter Generator
Sammelt News von verschiedenen IT-Quellen und erstellt einen Markdown-Newsletter
"""

import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

# Konfiguration
SOURCES = {
    "heise": "https://www.heise.de/news/",
    "golem": "https://www.golem.de/",
    "gamestar": "https://www.gamestar.de/news/",
    "chip": "https://www.chip.de/nachrichten",
    "pcwelt": "https://www.pcwelt.de/news",
    "pcgh": "https://www.pcgameshardware.de/",
    "computerbase": "https://www.computerbase.de/",
    "hardwareluxx": "https://www.hardwareluxx.de/",
    "tomshardware": "https://www.tomshardware.com/",
    "notebookcheck": "https://www.notebookcheck.com/",
    "4players": "https://www.4p.de/",
    "igorslab": "https://www.igorslab.de/",
    "dsogaming": "https://www.dsogaming.com/",
}

KEYWORDS_HARDWARE = [
    "grafikkarte", "gpu", "rtx", "radeon", "nvidia", "amd", "intel",
    "prozessor", "cpu", "mainboard", "ram", "ssd", "festplatte",
    "gehäuse", "netzteil", "kühler", "lüfter", "monitor", "bildschirm",
    "preis", "kosten", "euro", "teurer", "günstiger", "angebot"
]

KEYWORDS_SECURITY = [
    "sicherheitslücke", "sicherheits-update", "patch", "cve",
    "hack", "angriff", "malware", "virus", "ransomware",
    "datenklau", "datenleck", "bsi", "warnung"
]

KEYWORDS_GAMING = [
    "spiel", "game", "release", "launch", "ankündigung",
    "trailer", "gameplay", "remake", "remaster", "port",
    "mod", "benchmark", "fps", "raytracing", "dlss", "fsr"
]

def get_exchange_rates():
    """Holt aktuelle Wechselkurse von Yahoo Finance"""
    rates = {}
    
    # EUR/USD
    try:
        result = subprocess.run([
            "curl", "-s", 
            "https://query1.finance.yahoo.com/v8/finance/chart/EURUSD=X?interval=1d&range=1d",
            "-H", "User-Agent: Mozilla/5.0"
        ], capture_output=True, text=True)
        data = json.loads(result.stdout)
        meta = data["chart"]["result"][0]["meta"]
        rates["EUR/USD"] = {
            "price": meta["regularMarketPrice"],
            "previous": meta["chartPreviousClose"]
        }
    except Exception as e:
        rates["EUR/USD"] = {"error": str(e)}
    
    # Dollar Index
    try:
        result = subprocess.run([
            "curl", "-s",
            "https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB?interval=1d&range=1d",
            "-H", "User-Agent: Mozilla/5.0"
        ], capture_output=True, text=True)
        data = json.loads(result.stdout)
        meta = data["chart"]["result"][0]["meta"]
        rates["DXY"] = {
            "price": meta["regularMarketPrice"],
            "previous": meta["chartPreviousClose"]
        }
    except Exception as e:
        rates["DXY"] = {"error": str(e)}
    
    # NVIDIA
    try:
        result = subprocess.run([
            "curl", "-s",
            "https://query1.finance.yahoo.com/v8/finance/chart/NVDA?interval=1d&range=1d",
            "-H", "User-Agent: Mozilla/5.0"
        ], capture_output=True, text=True)
        data = json.loads(result.stdout)
        meta = data["chart"]["result"][0]["meta"]
        rates["NVDA"] = {
            "price": meta["regularMarketPrice"],
            "previous": meta["chartPreviousClose"]
        }
    except Exception as e:
        rates["NVDA"] = {"error": str(e)}
    
    return rates

def calculate_change(current, previous):
    """Berechnet prozentuale Veränderung"""
    if previous == 0:
        return 0
    return ((current - previous) / previous) * 100

def generate_newsletter():
    """Generiert den Newsletter für den aktuellen Tag"""
    today = datetime.now().strftime("%Y-%m-%d")
    today_display = datetime.now().strftime("%d. %B %Y")
    
    # Wechselkurse holen
    rates = get_exchange_rates()
    
    # Template erstellen
    content = f"""# 📊 Täglicher IT Newsletter – {today_display}

*Automatisch generiert von Mr. Crabs 🦀*

---

## 🎮 Grafikkarten & Gaming-Hardware

*Hier werden News zu GPUs, CPUs und Gaming-Hardware eingefügt*

---

## 💰 Hardware-Preise & Markt

*Hier werden Preisentwicklungen und Marktnews eingefügt*

---

## 🔒 Sicherheitslücken & Cybersecurity

*Hier werden Sicherheitswarnungen und Updates eingefügt*

---

## 🎮 Neue Spielankündigungen & Releases

*Hier werden Spielnews und Ankündigungen eingefügt*

---

## 💵 Währungsentwicklung

| Währung | Kurs | Veränderung |
|---------|------|-------------|
"""
    
    # EUR/USD
    if "EUR/USD" in rates and "error" not in rates["EUR/USD"]:
        eurusd = rates["EUR/USD"]
        change = calculate_change(eurusd["price"], eurusd["previous"])
        arrow = "⬆️" if change >= 0 else "⬇️"
        content += f"| **EUR/USD** | {eurusd['price']:.4f} | {change:+.2f}% {arrow} |\n"
    
    # Dollar Index
    if "DXY" in rates and "error" not in rates["DXY"]:
        dxy = rates["DXY"]
        change = calculate_change(dxy["price"], dxy["previous"])
        arrow = "⬆️" if change >= 0 else "⬇️"
        content += f"| **US Dollar Index** | {dxy['price']:.2f} | {change:+.2f}% {arrow} |\n"
    
    # NVIDIA
    if "NVDA" in rates and "error" not in rates["NVDA"]:
        nvda = rates["NVDA"]
        change = calculate_change(nvda["price"], nvda["previous"])
        arrow = "⬆️" if change >= 0 else "⬇️"
        content += f"| **NVIDIA (NVDA)** | {nvda['price']:.2f} USD | {change:+.2f}% {arrow} |\n"
    
    content += f"""
---

## 📝 Zusammenfassung

*Hier wird eine tägliche Zusammenfassung eingefügt*

---

*Quellen: {', '.join(SOURCES.keys())}*

📊 Generiert am {today_display}
"""
    
    return content, today

def save_newsletter(content, date):
    """Speichert den Newsletter als Markdown-Datei"""
    newsletters_dir = Path(__file__).parent.parent / "newsletters"
    newsletters_dir.mkdir(exist_ok=True)
    
    filepath = newsletters_dir / f"{date}.md"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    
    return filepath

def update_readme(date):
    """Aktualisiert die README.md mit dem neuen Newsletter-Link"""
    readme_path = Path(__file__).parent.parent / "README.md"
    
    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Neue Ausgabe hinzufügen
    new_entry = f"- [{date}](./newsletters/{date}.md)\n"
    
    if "## Ausgaben" in content:
        # Nach der Überschrift einfügen
        parts = content.split("## Ausgaben")
        if len(parts) == 2:
            lines = parts[1].split("\n")
            # Finde die erste leere Zeile nach der Liste
            insert_idx = 0
            for i, line in enumerate(lines):
                if line.strip().startswith("-"):
                    insert_idx = i + 1
            lines.insert(insert_idx, new_entry.strip())
            content = parts[0] + "## Ausgaben" + "\n".join(lines)
    
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    print("🦀 Generiere IT Newsletter...")
    content, date = generate_newsletter()
    filepath = save_newsletter(content, date)
    update_readme(date)
    print(f"✅ Newsletter gespeichert: {filepath}")
    print(f"🔗 Füge jetzt manuell die News von den Quellen hinzu!")
