import argparse
from datetime import date
from decimal import Decimal
from pathlib import Path

from expense_tracker.exceptions import ExpenseTrackerError
from expense_tracker.repositories.expense_repository import ExpenseRepository
from expense_tracker.services.expense_service import ExpenseService


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Track your expenses.")
    parser.add_argument(
        "--data-file",
        type=Path,
        default=Path("data") / "expenses.json",
        help="Path to the JSON data file (default: data/expenses.json).",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_command = commands.add_parser("add", help="Add an expense.")
    add_command.add_argument("description")
    add_command.add_argument("amount", type=Decimal)
    add_command.add_argument("--category", default="general")
    add_command.add_argument("--date", type=date.fromisoformat, default=date.today())

    commands.add_parser("list", help="List all expenses.")
    commands.add_parser("summary", help="Show the total of all expenses.")

    delete_command = commands.add_parser("delete", help="Delete an expense.")
    delete_command.add_argument("expense_id", type=int)
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    service = ExpenseService(ExpenseRepository(args.data_file))

    try:
        if args.command == "add":
            expense = service.add_expense(
                args.description, args.amount, args.category, args.date
            )
            print(
                f"Added expense #{expense.id}: {expense.description} "
                f"({expense.amount:.2f})"
            )
        elif args.command == "list":
            expenses = service.list_expenses()
            if not expenses:
                print("No expenses found.")
            for expense in expenses:
                print(
                    f"#{expense.id} | {expense.date.isoformat()} | "
                    f"{expense.category} | {expense.description} | "
                    f"{expense.amount:.2f}"
                )
        elif args.command == "summary":
            print(f"Total expenses: {service.total():.2f}")
        elif args.command == "delete":
            service.delete_expense(args.expense_id)
            print(f"Deleted expense #{args.expense_id}.")
    except ExpenseTrackerError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
