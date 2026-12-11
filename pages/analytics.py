
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import get_transactions

st.title("Expense Analytics")
st.caption("Explore your spending patterns.")

df = get_transactions()

if df.empty:
    st.info("Add transactions to view analytics.")
    st.stop()

df["date"] = pd.to_datetime(df["date"])

# Monthly spending
df["month"] = df["date"].dt.to_period("M").astype(str)

monthly = (
    df.groupby("month")["amount"]
    .sum()
    .reset_index()
)

st.subheader("Monthly Spending Trend")

fig = px.line(
    monthly,
    x="month",
    y="amount",
    markers=True,
    title="Monthly Expenses"
)

st.plotly_chart(fig, use_container_width=True)

# Category analysis
st.subheader("Category Analysis")

category = (
    df.groupby("category")["amount"]
    .sum()
    .reset_index()
    .sort_values("amount", ascending=False)
)

fig2 = px.bar(
    category,
    x="category",
    y="amount",
    color="amount",
    title="Expenses by Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Payment method analysis
st.subheader("Payment Methods")

payment = (
    df.groupby("payment_method")["amount"]
    .sum()
    .reset_index()
)

fig3 = px.pie(
    payment,
    names="payment_method",
    values="amount",
    hole=0.4
)

st.plotly_chart(fig3, use_container_width=True)

# Summary
st.subheader("Category Summary")

st.dataframe(
    category,
    use_container_width=True,
    hide_index=True
)
