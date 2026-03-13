"""
Vulnerable SQL sink in submodule. Callers from root pass user-controlled input.
SAST should flag: concatenating user input into SQL (SQL injection).
"""
import sqlite3


def get_user_by_id(user_id: str):
    """Builds SQL by string concatenation - vulnerable to SQL injection."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)")
    conn.execute("INSERT OR IGNORE INTO users VALUES (1, 'alice'), (2, 'bob')")
    query = "SELECT * FROM users WHERE id = " + user_id  # SQL injection sink
    cursor = conn.execute(query)
    row = cursor.fetchone()
    conn.close()
    return row
