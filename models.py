import sqlite3
import os

def init_db():
    os.makedirs("db", exist_ok=True)
    con = sqlite3.connect("db/expenses.db")
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS categories(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tx_date TEXT,
        description TEXT,
        amount REAL,
        category_id INTEGER,
        FOREIGN KEY(category_id) REFERENCES categories(id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS budgets(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        month TEXT,
        category TEXT,
        limit_amount REAL
    )
    """)

    con.commit()
    con.close()


if __name__ == "__main__":
    init_db()
