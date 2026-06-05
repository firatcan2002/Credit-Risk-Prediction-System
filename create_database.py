import sqlite3

conn = sqlite3.connect("credit.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    income INTEGER NOT NULL,
    debt INTEGER NOT NULL,
    credit_history INTEGER NOT NULL,
    age INTEGER NOT NULL,
    result TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database and predictions table created successfully.")