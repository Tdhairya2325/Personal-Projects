import sqlite3
from datetime import date

DB_PATH = "data/habits.db"

def connect():
    return sqlite3.connect(DB_PATH)

def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS daily_tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        task TEXT,
        score INTEGER,
        notes TEXT,
        mood TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_task(task, score, notes, mood):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO daily_tasks (date, task, score, notes, mood)
    VALUES (?, ?, ?, ?, ?)
    """, (date.today().isoformat(), task, score, notes, mood))

    conn.commit()
    conn.close()

def fetch_all():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM daily_tasks")
    rows = cur.fetchall()
    conn.close()
    return rows
