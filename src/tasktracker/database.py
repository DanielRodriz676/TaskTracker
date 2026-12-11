import sqlite3
import contextlib
from pathlib import Path

DB_DIR = Path.home() / ".tasktracker"
DB_PATH = DB_DIR / "tasks.db"


def ping():
    return "database ok"


def create_connection():
    DB_DIR.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_table():
    with contextlib.closing(create_connection()) as con:
        with con:
            with contextlib.closing(con.cursor()) as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    status TEXT NOT NULL CHECK (status IN ('todo', 'in-progress', 'done')) DEFAULT 'todo',
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )
