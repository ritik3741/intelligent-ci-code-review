import sqlite3
from datetime import datetime

DB_PATH = "database/reviews.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            repo TEXT,
            pr_number INTEGER,
            feedback TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_review(repo, pr_number, feedback):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reviews (repo, pr_number, feedback, created_at)
        VALUES (?, ?, ?, ?)
    """, (repo, pr_number, feedback, datetime.utcnow().isoformat()))

    conn.commit()
    conn.close()
