"""
Database initialization and connection handling for SQL injection challenges.

SECURITY NOTE: All vulnerable endpoints use READ-ONLY database connections
to prevent malicious file writes, table modifications, or data corruption.
"""

import sqlite3
import os
from contextlib import contextmanager


# Database paths
BASIC_DB = '/app/basic.db'
UNION_DB = '/app/union.db'
ERROR_DB = '/app/error.db'


@contextmanager
def get_readonly_connection(db_path):
    """
    Get a READ-ONLY database connection using SQLite URI mode.
    This prevents:
    - File writes via ATTACH/INTO OUTFILE
    - Table modifications (DROP, ALTER, UPDATE, DELETE)
    - Database corruption

    Users can only execute SELECT queries.
    """
    # Use URI mode with read-only flag
    uri = f'file:{db_path}?mode=ro'
    conn = sqlite3.connect(uri, uri=True)
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def get_write_connection(db_path):
    """Get a writable connection for initialization only."""
    conn = sqlite3.connect(db_path)
    try:
        yield conn
    finally:
        conn.close()


def init_basic_db():
    """
    Initialize basic.db for Challenge 1: Basic SQL Injection (Login Bypass)

    Challenge: Bypass login with ' OR 1=1--
    """
    with get_write_connection(BASIC_DB) as conn:
        cur = conn.cursor()

        # Drop existing table
        cur.execute("DROP TABLE IF EXISTS users")

        # Create users table
        cur.execute("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(50) NOT NULL,
                password VARCHAR(50) NOT NULL,
                email VARCHAR(100),
                role VARCHAR(20) DEFAULT 'user'
            )
        """)

        # Insert sample users
        users = [
            ('admin', 'super_secret_password_123', 'admin@sqlchallenge.local', 'admin'),
            ('alice', 'password123', 'alice@example.com', 'user'),
            ('bob', 'letmein', 'bob@example.com', 'user'),
            ('charlie', 'qwerty123', 'charlie@example.com', 'user'),
        ]

        cur.executemany(
            "INSERT INTO users (username, password, email, role) VALUES (?, ?, ?, ?)",
            users
        )

        conn.commit()

    # Set read-only permissions on the file
    os.chmod(BASIC_DB, 0o444)


def init_union_db():
    """
    Initialize union.db for Challenge 2: UNION-based SQL Injection

    Challenge: Use UNION SELECT to extract flag from secrets table
    """
    with get_write_connection(UNION_DB) as conn:
        cur = conn.cursor()

        # Drop existing tables
        cur.execute("DROP TABLE IF EXISTS products")
        cur.execute("DROP TABLE IF EXISTS secrets")

        # Create products table (user-visible)
        cur.execute("""
            CREATE TABLE products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(100) NOT NULL,
                description TEXT,
                price DECIMAL(10,2)
            )
        """)

        # Create secrets table (hidden - contains flag)
        cur.execute("""
            CREATE TABLE secrets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                key VARCHAR(50),
                value TEXT
            )
        """)

        # Insert sample products
        products = [
            ('Laptop', '15-inch laptop with 16GB RAM', 999.99),
            ('Mouse', 'Wireless optical mouse', 29.99),
            ('Keyboard', 'Mechanical keyboard with RGB', 149.99),
            ('Monitor', '27-inch 4K display', 399.99),
            ('Webcam', '1080p webcam with microphone', 79.99),
            ('Headphones', 'Noise-cancelling headphones', 199.99),
        ]

        cur.executemany(
            "INSERT INTO products (name, description, price) VALUES (?, ?, ?)",
            products
        )

        # Insert flag into secrets table
        with open('/app/flags/flag2.txt', 'r') as f:
            flag = f.read().strip()

        cur.execute(
            "INSERT INTO secrets (key, value) VALUES (?, ?)",
            ('flag', flag)
        )

        conn.commit()

    # Set read-only permissions
    os.chmod(UNION_DB, 0o444)


def init_error_db():
    """
    Initialize error.db for Challenge 3: Error-based SQL Injection

    Challenge: Extract flag character by character using boolean-based (true/false) responses
    """
    with get_write_connection(ERROR_DB) as conn:
        cur = conn.cursor()

        # Drop existing tables
        cur.execute("DROP TABLE IF EXISTS users")
        cur.execute("DROP TABLE IF EXISTS admin_secrets")

        # Create users table
        cur.execute("""
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(50) NOT NULL,
                is_admin INTEGER DEFAULT 0
            )
        """)

        # Create admin_secrets table (contains flag)
        cur.execute("""
            CREATE TABLE admin_secrets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                secret_data TEXT
            )
        """)

        # Insert sample users
        users = [
            ('alice', 0),
            ('bob', 0),
            ('charlie', 0),
            ('admin', 1),
        ]

        cur.executemany(
            "INSERT INTO users (username, is_admin) VALUES (?, ?)",
            users
        )

        # Insert flag into admin_secrets
        with open('/app/flags/flag3.txt', 'r') as f:
            flag = f.read().strip()

        cur.execute(
            "INSERT INTO admin_secrets (secret_data) VALUES (?)",
            (flag,)
        )

        conn.commit()

    # Set read-only permissions
    os.chmod(ERROR_DB, 0o444)


def init_all_databases():
    """Initialize all challenge databases."""
    print("Initializing databases...")
    init_basic_db()
    print("✓ basic.db initialized (read-only)")
    init_union_db()
    print("✓ union.db initialized (read-only)")
    init_error_db()
    print("✓ error.db initialized (read-only)")
    print("All databases ready!")


if __name__ == '__main__':
    # Create flags directory and sample flags if running standalone
    os.makedirs('/app/flags', exist_ok=True)

    # Create sample flags
    flags = {
        'flag1.txt': 'SC7{sql_1nj3ct10n_b4s1cs_0r_1_3qu4ls_1}',
        'flag2.txt': 'SC7{un10n_s3l3ct_4ll_th3_s3cr3ts}',
        'flag3.txt': 'SC7{3rr0r_b4s3d_b00l34n_1nj3ct10n}',
    }

    for filename, flag_content in flags.items():
        flag_path = f'/app/flags/{filename}'
        if not os.path.exists(flag_path):
            with open(flag_path, 'w') as f:
                f.write(flag_content)

    # Initialize all databases
    init_all_databases()
