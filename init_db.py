import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

cursor.execute("DELETE FROM users")

# Normal admin account
cursor.execute("""
INSERT INTO users (username, password)
VALUES (?, ?)
""", ("admin", "AdminPassword123"))

# SQL injection challenge account
cursor.execute("""
INSERT INTO users (username, password)
VALUES (?, ?)
""", ("' OR '1'='1' --", "any"))

conn.commit()
conn.close()

print("Database created successfully!")