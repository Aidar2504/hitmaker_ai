import sqlite3
import pandas as pd
from utils.constants import DB_NAME


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        genre TEXT,
        score REAL,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_log(filename, genre, score):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO logs (filename, genre, score) VALUES (?, ?, ?)",
        (filename, genre, score)
    )

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query("""
    SELECT filename as Track,
           genre as Genre,
           ROUND(score, 1) as Score,
           date as Date
    FROM logs
    ORDER BY id DESC
    LIMIT 5
    """, conn)

    conn.close()
    return df