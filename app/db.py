import os
import sqlite3


def connect():
    connection = sqlite3.connect(os.environ.get("CREWBOARD_DB", "crewboard.db"))
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = connect()
    with connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS tasks ("
            "id INTEGER PRIMARY KEY, "
            "title TEXT NOT NULL, "
            "status TEXT NOT NULL DEFAULT 'open')"
        )
    connection.close()


def count_tasks():
    connection = connect()
    count = connection.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    connection.close()
    return count
