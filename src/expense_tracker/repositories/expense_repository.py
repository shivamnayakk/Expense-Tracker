import json
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

from expense_tracker.exceptions import RepositoryError
from expense_tracker.models.expense import Expense


class ExpenseRepository:
    """Persists expenses as a JSON array."""

    def __init__(self, file_path: Path | str) -> None:
        self.file_path = Path(file_path)

    def list_all(self) -> list[Expense]:
        if not self.file_path.exists():
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as data_file:
                records = json.load(data_file)
            if not isinstance(records, list):
                raise ValueError("the top-level JSON value must be an array")
            return [self._from_record(record) for record in records]
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise RepositoryError(
                f"Could not read expenses from {self.file_path}: {error}"
            ) from error

    def save_all(self, expenses: list[Expense]) -> None:
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            records = [self._to_record(expense) for expense in expenses]
            with self.file_path.open("w", encoding="utf-8") as data_file:
                json.dump(records, data_file, indent=2)
                data_file.write("\n")
        except OSError as error:
            raise RepositoryError(
                f"Could not save expenses to {self.file_path}: {error}"
            ) from error

    @staticmethod
    def _to_record(expense: Expense) -> dict[str, object]:
        return {
            "id": expense.id,
            "description": expense.description,
            "amount": str(expense.amount),
            "category": expense.category,
            "date": expense.date.isoformat(),
        }

    @staticmethod
    def _from_record(record: object) -> Expense:
        if not isinstance(record, dict):
            raise ValueError("each expense record must be an object")
        try:
            return Expense(
                id=int(record["id"]),
                description=str(record["description"]),
                amount=Decimal(str(record["amount"])),
                category=str(record["category"]),
                date=date.fromisoformat(str(record["date"])),
            )
        except (InvalidOperation, TypeError) as error:
            raise ValueError(f"invalid expense record: {error}") from error
