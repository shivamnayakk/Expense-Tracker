import math
from datetime import date as date_type


def _validate_positive_number(value: object, field_name: str) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{field_name} must be a number.")

    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{field_name} must be a valid number.") from None

    if not math.isfinite(number):
        raise ValueError(f"{field_name} must be a finite number.")
    if number <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return number


def validate_budget(value: object) -> float:
    """Return a positive finite monthly budget as a float."""
    return _validate_positive_number(value, "Monthly budget")


def validate_expense_name(name: object) -> str:
    """Return a trimmed expense name, or raise ValueError if it is empty."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Expense name cannot be empty.")
    return name.strip()


def validate_category(category: object) -> str:
    """Return a trimmed category, or raise ValueError if it is empty."""
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category cannot be empty.")
    return category.strip()


def validate_expense_date(value: object) -> str:
    """Return an ISO date, defaulting to today when no date is provided."""
    if value is None:
        return date_type.today().isoformat()
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expense date must use YYYY-MM-DD format.")

    normalized_date = value.strip()
    try:
        parsed_date = date_type.fromisoformat(normalized_date)
    except ValueError:
        raise ValueError("Expense date must use YYYY-MM-DD format.") from None

    if parsed_date.isoformat() != normalized_date:
        raise ValueError("Expense date must use YYYY-MM-DD format.")
    return normalized_date


def validate_expense_amount(value: object) -> float:
    """Return a positive finite expense amount as a float."""
    return _validate_positive_number(value, "Expense amount")



def validate_expense_id(value : object) -> int:
    """ Return a possitive integer id """

    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError("Expense ID must be a positive integer.")

    if value <= 0:
        raise ValueError("Expense ID must be a positive integer.")

    return value

def validate_month(value: object) -> str:
    """Validate and return a month in YYYY-MM format."""
    if not isinstance(value, str):
        raise ValueError("Month must use YYYY-MM format.")

    month = value.strip()

    try:
        parsed_month = date_type.fromisoformat(f"{month}-01")
    except ValueError:
        raise ValueError("Month must use YYYY-MM format.") from None

    if parsed_month.strftime("%Y-%m") != month:
        raise ValueError("Month must use YYYY-MM format.")

    return month


def validate_search_keyword(keyword: object) -> str:
    if not isinstance(keyword, str) or not keyword.strip():
        raise ValueError("Search keyword cannot be empty.")

    return keyword.strip()

