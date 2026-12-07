import sqlite3



def ping():
    return "database ok"


def create_db():
    conexao = sqlite3.connect("tasks.db")
    return conexao

def create_table():
    cur = create_db().cursor()
    cur.execute(""" CREATE TABLE IF NOT EXISTS tasks ( id INTEGER PRIMARY KEY, name TEXT NOT NULL, description TEXT UNIQUE, status TEXT NOT NULL CHECK (status IN ('todo', 'in-progress', 'done')) DEFAULT 'todo',  created_at TEXT NOT NULL, updated_at TEXT NOT NULL) """)