import math
from dataclasses import asdict, dataclass, field
from datetime import date as date_type

@dataclass
class Expense:
    id : int
    name : str
    amount : float
    category : str
    date: str = field(default_factory=lambda: date_type.today().isoformat())


    def __post_init__(self) -> None:

        if isinstance(self.id , bool) or not isinstance(self.id , int) or self.id <= 0:
            raise ValueError(
                "Expense ID must be a possitive Integer ."
            )
 
        
        if not isinstance(self.name , str) or not self.name.strip():
            raise ValueError("Expense name cannot be empty .")

        self.name = self.name.strip()


        if  isinstance(self.amount , bool):
            raise ValueError("Amount must be a valid Number .")

        if not isinstance(self.category , str) or not self.category.strip():
            raise ValueError("Category cannot be Empty .")
        
        self.category = self.category.strip()

        try:
            amount = float(self.amount)
        except(TypeError , ValueError , OverflowError):
            raise ValueError("Amount must be valid Number .") from None

        
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be positive and finite.")
        self.amount = amount


        try:
            parsed_date = date_type.fromisoformat(self.date)
        except (TypeError, ValueError):
            raise ValueError("Date must use YYYY-MM-DD format.") from None

        if parsed_date.isoformat() != self.date:
            raise ValueError("Date must use YYYY-MM-DD format.")

    def to_dict(self) -> dict[str, int | str | float]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "Expense":
        required_fields = {"id", "name", "amount", "category"}
        if (
            not required_fields.issubset(data)
            or set(data) - required_fields - {"date"}
        ):
            raise ValueError("Expense record has an invalid shape.")
        return cls(
            id=data["id"],
            name=data["name"],
            amount=data["amount"],
            category=data["category"],
            date=data.get("date", date_type.today().isoformat()),
        )
        
        if not isinstance(self.date , str) or not self.date.strip():
            raise ValueError("Date Cannot be Empty")

        
        

    
  

