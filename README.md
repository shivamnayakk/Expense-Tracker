# Python Expense Tracker

A small command-line expense tracker that stores data in a local JSON file.

## Requirements

- Python 3.10+

## Install

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Usage

Run commands from the project root:

```powershell
python -m expense_tracker add "Coffee" 3.50 --category food
python -m expense_tracker list
python -m expense_tracker summary
python -m expense_tracker delete 1
```

By default, expenses are stored in `data/expenses.json`. Override the location
with `--data-file`, placed before the command:

```powershell
python -m expense_tracker --data-file expenses.json list
```

## Tests

```powershell
python -m pytest
```
