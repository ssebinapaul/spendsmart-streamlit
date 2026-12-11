
import streamlit as st
import pandas as pd

from utils.database import (
    get_transactions,
    add_transaction,
    delete_transaction
)

st.title("Transaction Management")
st.caption("Record and manage your daily expenses.")

categories = [
    "Food", "Transport", "Rent", "Utilities",
    "Education", "Entertainment", "Healthcare",
    "Shopping", "Other"
]

payment_methods = [
    "Cash", "Mobile Money", "Bank Transfer", "Card"
]

# Add transaction form
with st.expander("➕ Add New Expense", expanded=True):

    with st.form("expense_form"):

        date = st.date_input("Transaction Date")

        description = st.text_input("Description")

        category = st.selectbox(
            "Category", categories
        )

        amount = st.number_input(
            "Amount (UGX)",
            min_value=0.0,
            step=1000.0
        )

        payment_method = st.selectbox(
            "Payment Method", payment_methods
        )

        submitted = st.form_submit_button(
            "Save Expense",
            use_container_width=True
        )

        if submitted:

            if not description.strip() or amount <= 0:
                st.error(
                    "Enter a description and an amount greater than zero."
                )

            else:

                add_transaction(
                    date,
                    description.strip(),
                    category,
                    amount,
                    payment_method
                )

                st.success("Expense successfully added!")
                st.rerun()

# Retrieve records
df = get_transactions()

st.divider()

st.subheader("All Transactions")

if not df.empty:

    # Search/filter
    search = st.text_input("Search transactions")

    if search:
        df = df[
            df["description"].str.contains(
                search, case=False, na=False
            )
        ]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # Download
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Transactions CSV",
        data=csv_data,
        file_name="spendsmart_transactions.csv",
        mime="text/csv"
    )

    # Delete transaction
    st.subheader("Delete a Transaction")

    transaction_id = st.selectbox(
        "Select Transaction ID",
        df["id"].tolist()
    )

    if st.button("Delete Selected Transaction"):

        delete_transaction(transaction_id)

        st.success("Transaction deleted.")
        st.rerun()

else:
    st.info("No transactions found.")
