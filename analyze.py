import sqlite3
import pandas as pd

def get_data():
    con = sqlite3.connect("db/expenses.db")
    df = pd.read_sql_query("""
        SELECT t.tx_date, t.description, t.amount, c.name as category
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
    """, con)
    con.close()

    df["tx_date"] = pd.to_datetime(df["tx_date"])
    df["month"] = df["tx_date"].dt.to_period("M").astype(str)
    return df


def calculate_kpis(df):
    total_spend = -df[df.amount < 0]["amount"].sum()
    income = df[df.amount > 0]["amount"].sum()
    savings = income - total_spend

    return total_spend, income, savings
