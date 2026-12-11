
import streamlit as st
import pandas as pd

from utils.database import (
    get_transactions,
    get_budgets,
    save_budget
)

st.title("Monthly Budget Management")
st.caption("Set spending limits and monitor your expenses.")

# Set budget
with st.form("budget_form"):

    month = st.text_input(
        "Budget month (YYYY-MM)",
        placeholder="2026-03"
    )

    amount = st.number_input(
        "Monthly Budget (UGX)",
        min_value=1000.0,
        step=10000.0
    )

    submitted = st.form_submit_button("Save Budget")

    if submitted:

        try:
            pd.Period(month, freq="M")

            save_budget(month, amount)

            st.success("Budget saved successfully!")
            st.rerun()

        except ValueError:
            st.error("Enter a valid month in YYYY-MM format.")

# Retrieve budget and transaction information
budgets = get_budgets()
transactions = get_transactions()

st.divider()

st.subheader("Budget Performance")

if budgets.empty:
    st.info("No budgets have been created yet.")

else:

    for _, row in budgets.iterrows():

        month = row["month"]
        budget = row["amount"]

        monthly_expenses = transactions[
            transactions["date"].str.startswith(month)
        ]["amount"].sum()

        usage = monthly_expenses / budget

        st.write(f"### {month}")

        st.write(
            f"Budget: UGX {budget:,.0f}"
        )

        st.write(
            f"Spent: UGX {monthly_expenses:,.0f}"
        )

        st.progress(min(usage, 1.0))

        if usage > 1:
            st.error("Budget exceeded!")

        else:
            st.success(
                f"{(1 - usage) * 100:.1f}% of budget remaining"
            )
