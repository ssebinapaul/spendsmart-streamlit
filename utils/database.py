
import sqlite3
import pandas as pd
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "data" / "spendsmart.db"

CSV_PATH = BASE_DIR / "data" / "expenses.csv"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                payment_method TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                month TEXT UNIQUE NOT NULL,
                amount REAL NOT NULL
            )
        """)

        # Load sample data only when database is empty
        count = conn.execute(
            "SELECT COUNT(*) FROM transactions"
        ).fetchone()[0]

        if count == 0 and CSV_PATH.exists():

            df = pd.read_csv(CSV_PATH)

            df.to_sql(
                "transactions",
                conn,
                if_exists="append",
                index=False
            )


def get_transactions():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM transactions ORDER BY date DESC, id DESC",
            conn
        )


def add_transaction(date, description, category, amount, payment_method):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO transactions
            (date, description, category, amount, payment_method)
            VALUES (?, ?, ?, ?, ?)
        """, (
            str(date),
            description,
            category,
            amount,
            payment_method
        ))


def delete_transaction(transaction_id):

    with get_connection() as conn:

        conn.execute(
            "DELETE FROM transactions WHERE id = ?",
            (transaction_id,)
        )


def save_budget(month, amount):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO budgets (month, amount)
            VALUES (?, ?)
            ON CONFLICT(month)
            DO UPDATE SET amount = excluded.amount
        """, (month, amount))


def get_budgets():

    with get_connection() as conn:

        return pd.read_sql_query(
            "SELECT * FROM budgets ORDER BY month DESC",
            conn
        )
