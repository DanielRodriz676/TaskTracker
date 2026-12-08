import sqlite3
from pathlib import Path


def ping():
    return "database ok"


def create_connection():
    return sqlite3.connect(str(Path.home()) + "/TaskTracker/tasks.db")


def create_table():
    with create_connection() as con:
        cur = con.cursor()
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
    cur.close()
    con.close()
