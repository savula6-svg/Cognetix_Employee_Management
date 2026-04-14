import sqlite3

def connect():
    return sqlite3.connect("employees.db")

def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        emp_id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT UNIQUE,
        department TEXT,
        salary REAL
    )
    """)

    conn.commit()
    conn.close()