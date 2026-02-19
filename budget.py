import sqlite3
import pandas as pd

def set_budget(month, category, limit_amount):
    con = sqlite3.connect("db/expenses.db")
    con.execute("""
        INSERT INTO budgets (month, category, limit_amount)
        VALUES (?, ?, ?)
    """, (month, category, limit_amount))
    con.commit()
    con.close()


def check_budget(month):
    con = sqlite3.connect("db/expenses.db")

    spend = pd.read_sql_query("""
        SELECT c.name as category, -SUM(t.amount) as spend
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        WHERE t.amount < 0 AND strftime('%Y-%m', t.tx_date)=?
        GROUP BY c.name
    """, con, params=[month])

    budgets = pd.read_sql_query("""
        SELECT category, limit_amount FROM budgets WHERE month=?
    """, con, params=[month])

    con.close()

    merged = budgets.merge(spend, on="category", how="left").fillna(0)
    merged["over_by"] = merged["spend"] - merged["limit_amount"]

    return merged
