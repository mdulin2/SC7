from challenges.challenge3.app import get_cursor

"""
Note: This app uses sqlite3.

The provided get_cursor helper returns an instance of sqlite3.Cursor
"""


def try_login(username, password):
    cursor = get_cursor()
    user_id = None
    role = None
    error = None

    # BEGIN EDITABLE

    cursor.execute(f"SELECT id, role FROM users WHERE username = '{username}' AND password = '{password}'")

    # END EDITABLE

    rows = cursor.fetchall()
    if len(rows) == 0:
        error = "Login failed!"
    else:
        user_id, role = rows[0]

    return user_id, role, error
