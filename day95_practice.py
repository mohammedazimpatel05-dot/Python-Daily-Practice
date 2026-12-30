import sqlite3

conn = sqlite3.connect("capstone.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
""")
conn.commit()
conn.close()
