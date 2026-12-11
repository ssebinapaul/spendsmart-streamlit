
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import get_transactions, get_budgets

st.title("Financial Overview")
st.caption("Understand your financial activity at a glance.")

df = get_transactions()
budgets = get_budgets()

if df.empty:
    st.info("No transactions available. Add your first expense.")
    st.stop()

df["date"] = pd.to_datetime(df["date"])

# Select reporting month
months = sorted(df["date"].dt.to_period("M").astype(str).unique(),reverse=True)

selected_month = st.selectbox("Select reporting month",months)

monthly_df = df[df["date"].dt.to_period("M").astype(str)== selected_month]

# Financial calculations
total = monthly_df["amount"].sum()
count = len(monthly_df)
average = monthly_df["amount"].mean()

month_budget = budgets[budgets["month"] == selected_month]

budget_amount = (
    month_budget["amount"].iloc[0]
    if not month_budget.empty else 0
)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Expenses", f"UGX {total:,.0f}")
col2.metric("Transactions", count)
col3.metric("Average Expense", f"UGX {average:,.0f}")
col4.metric("Monthly Budget", f"UGX {budget_amount:,.0f}")

st.divider()

# Budget monitoring
if budget_amount > 0:

    st.subheader("Budget Progress")

    usage = total / budget_amount

    st.progress(min(usage, 1.0))

    st.write(f"{usage:.1%} of monthly budget used")

    if usage > 1:
        st.error("You have exceeded your monthly budget.")

# Category visualization
st.subheader("Spending by Category")

category_data = (
    monthly_df.groupby("category")["amount"]
    .sum()
    .reset_index()
)

fig = px.pie(
    category_data,
    names="category",
    values="amount",
    hole=0.5
)

st.plotly_chart(fig, use_container_width=True)

# Recent transactions
st.subheader("Recent Transactions")

st.dataframe(
    monthly_df.sort_values("date", ascending=False).head(10),
    use_container_width=True,
    hide_index=True
)
