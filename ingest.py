import pandas as pd
import sqlite3

def load_csv(file):
    df = pd.read_csv(file)
    df["tx_date"] = pd.to_datetime(df["Date"]).dt.date.astype(str)
    df["description"] = df["Description"].astype(str)
    df["amount"] = pd.to_numeric(df["Amount"])
    return df[["tx_date", "description", "amount"]]


def insert_transactions(df):
    con = sqlite3.connect("db/expenses.db")
    cur = con.cursor()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO transactions (tx_date, description, amount)
            VALUES (?, ?, ?)
        """, (row["tx_date"], row["description"], row["amount"]))

    con.commit()
    con.close()
