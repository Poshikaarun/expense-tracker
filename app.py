import streamlit as st
from models import init_db
from ingest import load_csv, insert_transactions
from categorize import categorize
from analyze import get_data, calculate_kpis
from budget import set_budget, check_budget
from report import export_month
import matplotlib.pyplot as plt

init_db()

st.title("💸 Personal Expense Tracker")

uploaded = st.file_uploader("Upload CSV")

if uploaded:
    df = load_csv(uploaded)
    insert_transactions(df)
    categorize()
    st.success("Data Uploaded & Categorized!")

df = get_data()

if not df.empty:

    months = sorted(df["month"].unique())
    selected_month = st.selectbox("Select Month", months)

    df_month = df[df["month"] == selected_month]

    total_spend, income, savings = calculate_kpis(df_month)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Spend", f"₹{total_spend:.2f}")
    col2.metric("Income", f"₹{income:.2f}")
    col3.metric("Savings", f"₹{savings:.2f}")

    st.subheader("Category Spending")
    cat_data = -df_month[df_month.amount < 0].groupby("category")["amount"].sum()
    st.bar_chart(cat_data)

    st.subheader("Set Budget")
    category = st.selectbox("Category", df["category"].dropna().unique())
    limit = st.number_input("Limit Amount", min_value=0.0)
    if st.button("Save Budget"):
        set_budget(selected_month, category, limit)
        st.success("Budget Saved!")

    st.subheader("Budget Check")
    st.dataframe(check_budget(selected_month))

    if st.button("Export Monthly Report"):
        path = export_month(selected_month)
        st.success(f"Exported to {path}")
