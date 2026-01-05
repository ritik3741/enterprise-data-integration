import sqlite3

conn = sqlite3.connect("enterprise.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    dept TEXT,
    salary INTEGER,
    source TEXT,
    load_date TEXT
)
""")

conn.commit()
conn.close()
