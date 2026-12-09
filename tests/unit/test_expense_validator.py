from decimal import Decimal

import pytest

from expense_tracker.exceptions import ValidationError
from expense_tracker.validators.expense_validator import validate_expense


@pytest.mark.parametrize(
    "description, amount, category",
    [
        ("", "1.00", "food"),
        ("Lunch", "0", "food"),
        ("Lunch", "-2", "food"),
        ("Lunch", "NaN", "food"),
        ("Lunch", "1.00", " "),
        ("Lunch", "not-a-number", "food"),
    ],
)
def test_invalid_expenses_are_rejected(description, amount, category):
    with pytest.raises(ValidationError):
        validate_expense(description, amount, category)


def test_valid_amount_is_decimal():
    assert validate_expense("Lunch", "12.50", "food") == Decimal("12.50")
