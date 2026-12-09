from datetime import date
from decimal import Decimal

import pytest

from expense_tracker.exceptions import ExpenseNotFoundError
from expense_tracker.repositories.expense_repository import ExpenseRepository
from expense_tracker.services.expense_service import ExpenseService


@pytest.fixture
def service(tmp_path):
    return ExpenseService(ExpenseRepository(tmp_path / "expenses.json"))


def test_add_list_and_total_expenses(service):
    first = service.add_expense(" Lunch ", "12.50", " food ", date(2026, 1, 2))
    second = service.add_expense("Bus", Decimal("2.25"))

    assert first.description == "Lunch"
    assert service.list_expenses() == [first, second]
    assert service.total() == Decimal("14.75")


def test_delete_missing_expense_raises(service):
    with pytest.raises(ExpenseNotFoundError):
        service.delete_expense(99)
