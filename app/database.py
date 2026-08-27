import os
import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver

from app.config import DATABASE_PATH


def create_database_directory():
    directory = os.path.dirname(DATABASE_PATH)

    if directory:
        os.makedirs(directory, exist_ok=True)


def get_connection():
    create_database_directory()

    return sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )


def get_checkpointer():
    connection = get_connection()

    return SqliteSaver(
        conn=connection
    )