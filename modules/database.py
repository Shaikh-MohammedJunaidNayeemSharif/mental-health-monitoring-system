import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'instance', 'mental_health.db')


def get_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create database tables if they don't exist."""
    conn = get_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS analysis_log (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            input_text  TEXT    NOT NULL,
            emotion     TEXT    NOT NULL,
            confidence  REAL    NOT NULL,
            alert_level TEXT    NOT NULL,
            timestamp   TEXT    NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    print(f"Database initialized at: {DB_PATH}")


def log_result(input_text, emotion, confidence, alert_level):
    """Save analysis result to database."""
    try:
        conn = get_connection()
        conn.execute(
            'INSERT INTO analysis_log (input_text, emotion, confidence, alert_level, timestamp) VALUES (?,?,?,?,?)',
            (input_text[:500], emotion, round(confidence, 4), alert_level, datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        )
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"DB log error: {e}")


def get_history(limit=20):
    """Get recent analysis history."""
    try:
        conn = get_connection()
        rows = conn.execute(
            'SELECT * FROM analysis_log ORDER BY id DESC LIMIT ?', (limit,)
        ).fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        print(f"DB read error: {e}")
        return []
