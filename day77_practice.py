import sqlite3

# 1. Connect to the database (creates test.db if it doesn't exist)
conn = sqlite3.connect("test.db")

# 2. Ensure the table exists before inserting into it
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER
    )
""")

# 3. Insert a record using '?' placeholders to prevent SQL injection
conn.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Asha", 28))

# 4. Save (commit) the changes and close the connection
conn.commit()
conn.close()
