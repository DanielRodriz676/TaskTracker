import tasktracker.database as database

def ping():
    return f"tasks ok -> {database.ping()}"
