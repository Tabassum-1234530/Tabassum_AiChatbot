import sqlite3

conn = sqlite3.connect("chatbot.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id TEXT,

    role TEXT,

    content TEXT

)
""")

conn.commit()

conn.close()

print("Database Created!")