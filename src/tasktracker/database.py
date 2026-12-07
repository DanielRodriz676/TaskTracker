import sqlite3


def ping():
    return "database ok"


def create_connection():
    return sqlite3.connect("tasks.db")


def create_table():
    con = create_connection()
    cur = con.cursor()
    cur.execute(
        """ CREATE TABLE IF NOT EXISTS tasks ( id INTEGER PRIMARY KEY, name TEXT NOT NULL, description TEXT, status TEXT NOT NULL CHECK (status IN ('todo', 'in-progress', 'done')) DEFAULT 'todo',  created_at TEXT NOT NULL, updated_at TEXT NOT NULL) """
    )
    cur.close()
