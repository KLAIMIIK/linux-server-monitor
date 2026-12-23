import sqlite3

DB_PATH = "monitor.db"
OUT_PATH = "/var/www/html/index.html"

conn = sqlite3.connect(DB_PATH)
rows = conn.execute(
    "SELECT checked_at, load_1m, ram_percent, disk_percent, nginx_status FROM checks ORDER BY id DESC LIMIT 10"
).fetchall()
conn.close()

latest = rows[0] if rows else ("-", 0, 0, 0, "unknown")
status_color = "#22c55e" if latest[4] == "active" else "#ef4444"

table_rows = ""
for r in rows:
    table_rows += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}%</td><td>{r[3]}%</td><td>{r[4]}</td></tr>\n"

html = f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="30">
  <title>Linux Server Monitor</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #0f172a; color: #e2e8f0; max-width: 820px; margin: 40px auto; padding: 0 20px; }}
    h1 {{ margin-bottom: 4px; }}
    .sub {{ color: #94a3b8; margin-bottom: 24px; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 28px; }}
    .card {{ background: #1e293b; padding: 18px; border-radius: 12px; }}
    .label {{ font-size: 13px; color: #94a3b8; }}
    .val {{ font-size: 28px; font-weight: 700; margin-top: 6px; }}
    table {{ width: 100%; border-collapse: collapse; background: #1e293b; border-radius: 12px; overflow: hidden; }}
    th, td {{ padding: 10px 14px; text-align: left; border-bottom: 1px solid #334155; font-size: 14px; }}
    th {{ color: #94a3b8; }}
  </style>
</head>
<body>
  <h1>Linux Server Monitor</h1>
  <div class="sub">Letzter Check: {latest[0]} (aktualisiert alle 30 Sekunden)</div>
  <div class="grid">
    <div class="card"><div class="label">CPU-Last (1m)</div><div class="val">{latest[1]}</div></div>
    <div class="card"><div class="label">RAM belegt</div><div class="val">{latest[2]}%</div></div>
    <div class="card"><div class="label">Festplatte</div><div class="val">{latest[3]}%</div></div>
    <div class="card"><div class="label">Nginx</div><div class="val" style="color:{status_color}">{latest[4]}</div></div>
  </div>
  <table>
    <thead><tr><th>Zeitpunkt</th><th>CPU-Last</th><th>RAM</th><th>Festplatte</th><th>Nginx</th></tr></thead>
    <tbody>{table_rows}</tbody>
  </table>
</body>
</html>
"""

with open(OUT_PATH, "w") as f:
    f.write(html)
print("Dashboard erstellt!")
