from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Expense:
    id: int
    description: str
    amount: Decimal
    category: str
    date: date
