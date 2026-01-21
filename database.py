import sqlite3
import datetime
from contextlib import contextmanager

DB_NAME = 'scores.db'

@contextmanager
def get_db():
    """Context manager for database connections"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def init_db():
    """Initialize the database and create tables"""
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                score INTEGER NOT NULL,
                max_score INTEGER NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        # Create index for faster leaderboard queries
        conn.execute('''
            CREATE INDEX IF NOT EXISTS idx_score ON scores(score DESC)
        ''')

def save_score(username, score, max_score):
    """Save a score to the database"""
    with get_db() as conn:
        conn.execute('''
            INSERT INTO scores (username, score, max_score, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (username, score, max_score, datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')))

def get_leaderboard(limit=10):
    """Get the top scores from the database"""
    with get_db() as conn:
        cursor = conn.execute('''
            SELECT username, score, max_score, timestamp
            FROM scores
            ORDER BY score DESC, timestamp ASC
            LIMIT ?
        ''', (limit,))
        return [dict(row) for row in cursor.fetchall()]

def get_user_best_score(username):
    """Get the best score for a specific user"""
    with get_db() as conn:
        cursor = conn.execute('''
            SELECT MAX(score) as best_score
            FROM scores
            WHERE username = ?
        ''', (username,))
        result = cursor.fetchone()
        return result['best_score'] if result and result['best_score'] else 0
