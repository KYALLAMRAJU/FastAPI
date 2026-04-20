import sqlite3

conn = sqlite3.connect('fastpi.db')
cur = conn.cursor()
tables = cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print('Tables:', tables)
for t in tables:
    count = cur.execute(f"SELECT COUNT(*) FROM {t[0]}").fetchone()
    print(f"  {t[0]}: {count[0]} rows")
conn.close()

