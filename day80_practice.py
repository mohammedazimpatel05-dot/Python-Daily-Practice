import sqlite3

# 1. Connect to the database (creates inv.db if it doesn't exist)
conn = sqlite3.connect("inv.db")

# 2. Create the table safely
conn.execute("""
    CREATE TABLE IF NOT EXISTS inventory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        price REAL
    )
""")

# 3. Save changes and close the connection
conn.commit()
conn.close()
