"""Unit tests for the Personal Expense and Budget Analyzer."""

import tempfile
import unittest
from pathlib import Path

from expense_tracker import analytics
from expense_tracker.exceptions import InvalidAmountError, InvalidDateError
from expense_tracker.models import Expense
from expense_tracker.storage import ExpenseStorage


class TestExpenseTracker(unittest.TestCase):
    """Covers models, analytics, and file storage."""

    def test_expense_validation_errors(self) -> None:
        with self.assertRaises(InvalidAmountError):
            Expense(category="Food", amount=-50)
        with self.assertRaises(InvalidDateError):
            Expense(category="Food", amount=100, date="2026/12/08")

    def test_analytics_and_budget_alerts(self) -> None:
        items = [
            Expense("food", 300, "2026-12-01", "Lunch"),
            Expense("Food", 250, "2026-12-02", "Dinner"),
            Expense("Travel", 120, "2026-12-02", "Bus"),
        ]
        totals = analytics.category_totals(items)
        self.assertEqual(totals["Food"], 550.0)
        self.assertEqual(totals["Travel"], 120.0)
        self.assertEqual(analytics.total_spend(items), 670.0)

        alerts = analytics.check_budget_alerts(items, {"Food": 500.0, "Travel": 140.0})
        self.assertEqual(len(alerts), 2)
        self.assertIn("OVER BUDGET: Food", alerts[0])
        self.assertIn("WARNING: Travel", alerts[1])

    def test_storage_round_trip_and_exports(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            storage = ExpenseStorage(Path(tmp))
            items = [Expense("Books", 450.5, "2026-12-05", "Python textbook")]
            storage.save_expenses(items)
            storage.save_budgets({"Books": 1000.0})

            loaded = storage.load_expenses()
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].category, "Books")
            self.assertEqual(storage.load_budgets()["Books"], 1000.0)

            csv_path = storage.export_csv(loaded)
            report_path = storage.export_report(
                analytics.format_summary_report(loaded, {"Books": 1000.0})
            )
            self.assertTrue(csv_path.exists())
            self.assertTrue(report_path.exists())


if __name__ == "__main__":
    unittest.main()
