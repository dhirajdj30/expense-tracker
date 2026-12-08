"""Data models for expenses and category budgets."""

from datetime import datetime
import uuid

from expense_tracker.exceptions import InvalidAmountError, InvalidDateError


def validate_amount(value: float) -> float:
    """Validate and return a positive float rounded to 2 decimal places."""
    try:
        amount = float(value)
    except (TypeError, ValueError) as exc:
        raise InvalidAmountError(f"Invalid numeric amount: {value}") from exc
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero.")
    return round(amount, 2)


def validate_date(date_str: str) -> str:
    """Validate YYYY-MM-DD date string and return normalized string."""
    try:
        parsed = datetime.strptime(date_str.strip(), "%Y-%m-%d")
    except (AttributeError, ValueError) as exc:
        raise InvalidDateError(
            f"Invalid date '{date_str}'. Expected format: YYYY-MM-DD."
        ) from exc
    return parsed.strftime("%Y-%m-%d")


class Expense:
    """Represents a single expense entry."""

    def __init__(
        self,
        category: str,
        amount: float,
        date: str | None = None,
        description: str = "",
        expense_id: str | None = None,
    ) -> None:
        clean_cat = category.strip().title()
        if not clean_cat:
            raise ValueError("Category cannot be empty.")
        self.expense_id = expense_id or uuid.uuid4().hex[:8]
        self.category = clean_cat
        self.amount = validate_amount(amount)
        self.date = (
            validate_date(date)
            if date
            else datetime.now().strftime("%Y-%m-%d")
        )
        self.description = description.strip()

    def to_dict(self) -> dict[str, str | float]:
        """Serialize expense to a JSON-compatible dictionary."""
        return {
            "expense_id": self.expense_id,
            "date": self.date,
            "category": self.category,
            "amount": self.amount,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, data: dict[str, str | float]) -> "Expense":
        """Create an Expense instance from a dictionary."""
        return cls(
            category=str(data["category"]),
            amount=float(data["amount"]),
            date=str(data["date"]),
            description=str(data.get("description", "")),
            expense_id=str(data["expense_id"]),
        )

    def __lt__(self, other: "Expense") -> bool:
        return self.amount < other.amount

    def __str__(self) -> str:
        desc = f" | {self.description}" if self.description else ""
        return (
            f"[{self.expense_id}] {self.date} | {self.category:<12} | "
            f"{self.amount:>8.2f}{desc}"
        )
