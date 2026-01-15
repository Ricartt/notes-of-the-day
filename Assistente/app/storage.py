import sqlite3
import json
import os
from contextlib import contextmanager

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "journal.db")


@contextmanager
def get_connection():
    conn = sqlite3.connect(
        DB_PATH,
        timeout=30,
        check_same_thread=False
    )
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        cur = conn.cursor()

        # Evita corrupção em reloads
        cur.execute("PRAGMA journal_mode=WAL;")
        cur.execute("PRAGMA synchronous=NORMAL;")

        cur.execute("""
            CREATE TABLE IF NOT EXISTS journal_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                analysis TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_entry(text: str, analysis: dict):
    analysis_json = json.dumps(analysis, ensure_ascii=False)

    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO journal_entries (text, analysis) VALUES (?, ?)",
            (text, analysis_json)
        )


def get_history(limit: int = 30):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT created_at, text, analysis
            FROM journal_entries
            ORDER BY created_at DESC
            LIMIT ?
        """, (limit,))

        rows = cur.fetchall()

    history = []

    for created_at, text, analysis_json in rows:
        try:
            analysis = json.loads(analysis_json)
        except json.JSONDecodeError:
            continue  # ignora entradas corrompidas

        history.append({
            "created_at": created_at,
            "text": text,
            "summary": analysis.get("summary", ""),
            "emotions": analysis.get("emotions", []),
            "themes": analysis.get("themes", []),
            "intensity": analysis.get("intensity", "")
        })

    return history


def clear_history():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM journal_entries")
