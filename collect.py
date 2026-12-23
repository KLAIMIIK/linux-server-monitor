import os
import shutil
import sqlite3
import subprocess
from datetime import datetime

DB_PATH = "monitor.db"

def get_ram_percent():
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            parts = line.split()
            info[parts[0].rstrip(":")] = int(parts[1])
    used = info["MemTotal"] - info["MemAvailable"]
    return round(used / info["MemTotal"] * 100, 1)

def get_disk_percent():
    total, used, _ = shutil.disk_usage("/")
    return round(used / total * 100, 1)

def get_load_1m():
    return round(os.getloadavg()[0], 2)

def get_nginx_status():
    res = subprocess.run(["systemctl", "is-active", "nginx"], capture_output=True, text=True)
    return res.stdout.strip() or "unknown"

conn = sqlite3.connect(DB_PATH)
conn.execute("""
    CREATE TABLE IF NOT EXISTS checks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        checked_at TEXT,
        load_1m REAL,
        ram_percent REAL,
        disk_percent REAL,
        nginx_status TEXT
    )
""")
conn.execute(
    "INSERT INTO checks (checked_at, load_1m, ram_percent, disk_percent, nginx_status) VALUES (?, ?, ?, ?, ?)",
    (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), get_load_1m(), get_ram_percent(), get_disk_percent(), get_nginx_status())
)
conn.commit()
conn.close()
print("Check gespeichert!")
