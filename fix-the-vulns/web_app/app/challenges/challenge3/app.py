import sqlite3
import uuid

conn = sqlite3.connect(":memory:", check_same_thread=False)

def sql_init():
    # Connect to an in-memory SQLite database
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)")
    cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("admin", str(uuid.uuid4()), "admin"))
    cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("ken", "123456", "user"))
    conn.commit()

    # Query the data
    cursor.execute("SELECT * FROM users")

sql_init()


def get_cursor():
    cursor = conn.cursor()
    return cursor
