from tasktracker import database

def ping():
    return f"tasks ok -> {database.ping()}"


def inicializar():
    database.create_table()