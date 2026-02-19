import sqlite3
import re

RULES = {
    "Food": ["swiggy", "zomato", "restaurant"],
    "Transport": ["uber", "ola", "fuel"],
    "Shopping": ["amazon", "flipkart"],
    "Bills": ["electric", "wifi", "mobile"],
    "Income": ["salary"]
}

def categorize():
    import sqlite3

    con = sqlite3.connect("db/expenses.db")
    cur = con.cursor()

    cur.execute("SELECT id, amount FROM transactions")
    rows = cur.fetchall()

    cat_map = {
        "Income": 1,
        "Expense": 2
    }

    for row in rows:
        tx_id = row[0]
        amt = row[1]

        # SAFE conversion
        try:
            amt = float(amt)
        except (TypeError, ValueError):
            amt = 0

        # ALWAYS assign value
        if amt > 0:
            assigned = "Income"
        else:
            assigned = "Expense"

        if assigned not in cat_map:
            continue

        category_id = cat_map[assigned]

        cur.execute(
            "UPDATE transactions SET category_id=? WHERE id=?",
            (category_id, tx_id)
        )

    con.commit()
    con.close()