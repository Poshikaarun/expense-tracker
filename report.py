import pandas as pd
import sqlite3
import os

def export_month(month):
    os.makedirs("exports", exist_ok=True)
    con = sqlite3.connect("db/expenses.db")

    df = pd.read_sql_query("""
        SELECT t.tx_date, t.description, t.amount, c.name as category
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        WHERE strftime('%Y-%m', t.tx_date)=?
    """, con, params=[month])

    summary = -df[df.amount < 0].groupby("category")["amount"].sum()

    path = f"exports/{month}_report.xlsx"
    with pd.ExcelWriter(path) as writer:
        df.to_excel(writer, sheet_name="Transactions", index=False)
        summary.to_excel(writer, sheet_name="Summary")

    con.close()
    return path
