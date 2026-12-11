
import streamlit as st

from utils.database import initialize_database

# Configure application
st.set_page_config(page_title="SpendSmart",page_icon="💰",layout="wide")

# Initialize database
initialize_database()

# Define pages
overview = st.Page("pages/overview.py",title="Overview",icon=":material/dashboard:",default=True)

transactions = st.Page("pages/transactions.py",title="Transactions",icon=":material/receipt_long:")

analytics = st.Page("pages/analytics.py",title="Analytics",icon=":material/analytics:")

budget = st.Page("pages/budget.py",title="Budget",icon=":material/account_balance_wallet:")

about = st.Page("pages/about.py",title="About",icon=":material/info:")


from pathlib import Path

def load_css():

    css_path = (
        Path(__file__).parent
        / "assets"
        / "style.css"
    )

    with open(css_path, encoding="utf-8") as file:

        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# Navigation
navigation = st.navigation([overview,transactions,analytics,budget,about])

# Application branding
st.sidebar.title("💰 SpendSmart")
st.sidebar.caption("Personal Finance Dashboard")

navigation.run()
