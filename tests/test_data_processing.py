
import pandas as pd


def test_expense_total():

    data = pd.DataFrame({
        "amount": [10000, 20000, 30000]
    })

    assert data["amount"].sum() == 60000


def test_transaction_count():

    data = pd.DataFrame({
        "description": ["Food", "Transport", "Rent"]
    })

    assert len(data) == 3


def test_category_total():

    data = pd.DataFrame({
        "category": ["Food", "Food", "Transport"],
        "amount": [10000, 20000, 15000]
    })

    result = data.groupby("category")["amount"].sum()

    assert result["Food"] == 30000
    assert result["Transport"] == 15000
