from datetime import date
from decimal import Decimal

from expense_tracker.exceptions import ExpenseNotFoundError
from expense_tracker.models.expense import Expense
from expense_tracker.repositories.expense_repository import ExpenseRepository
from expense_tracker.validators.expense_validator import validate_expense


class ExpenseService:
    def __init__(self, repository: ExpenseRepository) -> None:
        self.repository = repository

    def add_expense(
        self,
        description: str,
        amount: Decimal | str | int | float,
        category: str = "general",
        expense_date: date | None = None,
    ) -> Expense:
        validated_amount = validate_expense(description, amount, category)
        expenses = self.repository.list_all()
        expense = Expense(
            id=max((item.id for item in expenses), default=0) + 1,
            description=description.strip(),
            amount=validated_amount,
            category=category.strip(),
            date=expense_date or date.today(),
        )
        expenses.append(expense)
        self.repository.save_all(expenses)
        return expense

    def list_expenses(self) -> list[Expense]:
        return self.repository.list_all()

    def delete_expense(self, expense_id: int) -> None:
        expenses = self.repository.list_all()
        remaining = [expense for expense in expenses if expense.id != expense_id]
        if len(remaining) == len(expenses):
            raise ExpenseNotFoundError(f"Expense #{expense_id} was not found.")
        self.repository.save_all(remaining)

    def total(self) -> Decimal:
        return sum(
            (expense.amount for expense in self.repository.list_all()), Decimal("0")
        )
