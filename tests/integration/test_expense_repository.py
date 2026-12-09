from datetime import date
from decimal import Decimal

from expense_tracker.models.expense import Expense
from expense_tracker.repositories.expense_repository import ExpenseRepository


def test_expenses_round_trip_to_json(tmp_path):
    repository = ExpenseRepository(tmp_path / "nested" / "expenses.json")
    expense = Expense(1, "Lunch", Decimal("12.50"), "food", date(2026, 1, 2))

    repository.save_all([expense])

    assert repository.list_all() == [expense]
