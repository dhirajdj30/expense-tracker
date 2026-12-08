"""JSON, CSV, and text report persistence for expenses and budgets."""

import csv
import json
from pathlib import Path

from expense_tracker.models import Expense


class ExpenseStorage:
    """Manages reading and writing expense and budget data to disk."""

    def __init__(self, data_dir: str | Path = "data") -> None:
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.expenses_file = self.data_dir / "expenses.json"
        self.budgets_file = self.data_dir / "budgets.json"

    def load_expenses(self) -> list[Expense]:
        """Load expenses from JSON storage, returning an empty list if missing."""
        if not self.expenses_file.exists():
            return []
        try:
            raw = json.loads(self.expenses_file.read_text(encoding="utf-8"))
            return [Expense.from_dict(item) for item in raw]
        except (json.JSONDecodeError, KeyError, ValueError):
            return []

    def save_expenses(self, expenses: list[Expense]) -> None:
        """Persist all expenses to JSON storage."""
        payload = [exp.to_dict() for exp in expenses]
        self.expenses_file.write_text(
            json.dumps(payload, indent=2), encoding="utf-8"
        )

    def load_budgets(self) -> dict[str, float]:
        """Load category budget limits from JSON storage."""
        if not self.budgets_file.exists():
            return {}
        try:
            raw = json.loads(self.budgets_file.read_text(encoding="utf-8"))
            return {str(k): float(v) for k, v in raw.items()}
        except (json.JSONDecodeError, ValueError):
            return {}

    def save_budgets(self, budgets: dict[str, float]) -> None:
        """Persist category budget limits to JSON storage."""
        self.budgets_file.write_text(
            json.dumps(budgets, indent=2), encoding="utf-8"
        )

    def export_csv(self, expenses: list[Expense], filename: str = "expenses.csv") -> Path:
        """Export expense records to a CSV file inside the data directory."""
        target = self.data_dir / filename
        fields = ["expense_id", "date", "category", "amount", "description"]
        with target.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for exp in expenses:
                writer.writerow(exp.to_dict())
        return target

    def export_report(self, report_text: str, filename: str = "summary_report.txt") -> Path:
        """Write a formatted text summary report to the data directory."""
        target = self.data_dir / filename
        target.write_text(report_text, encoding="utf-8")
        return target
