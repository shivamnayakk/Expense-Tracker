from decimal import Decimal, InvalidOperation

from expense_tracker.exceptions import ValidationError


def validate_expense(
    description: str, amount: Decimal | str | int | float, category: str
) -> Decimal:
    if not isinstance(description, str) or not description.strip():
        raise ValidationError("Description must not be empty.")
    if not isinstance(category, str) or not category.strip():
        raise ValidationError("Category must not be empty.")

    try:
        validated_amount = Decimal(str(amount))
    except (InvalidOperation, ValueError, TypeError) as error:
        raise ValidationError("Amount must be a valid number.") from error

    if not validated_amount.is_finite() or validated_amount <= 0:
        raise ValidationError("Amount must be a positive finite number.")
    return validated_amount
