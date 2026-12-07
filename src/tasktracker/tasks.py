from tasktracker import database


def ping():
    return f"tasks ok -> {database.ping()}"


def initialize():
    database.create_table()
