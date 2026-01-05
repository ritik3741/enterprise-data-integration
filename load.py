import sqlite3
from transform import transform_data
import logging
from logger_config import *

conn = sqlite3.connect("enterprise.db")
cursor = conn.cursor()

df = transform_data()

for _, row in df.iterrows():
    try:
        cursor.execute("""
        INSERT OR IGNORE INTO employees VALUES (?, ?, ?, ?, ?, ?)
        """, tuple(row))
    except Exception as e:
        print("Error:", e)

conn.commit()
conn.close()

print("Data load completed")
