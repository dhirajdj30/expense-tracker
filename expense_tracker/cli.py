"""Interactive CLI menu and dictionary-dispatch controller."""

from expense_tracker import analytics
from expense_tracker.exceptions import ExpenseNotFoundError, ExpenseTrackerError
from expense_tracker.models import Expense, validate_amount
from expense_tracker.storage import ExpenseStorage


class ExpenseCLI:
    """Command-line interface for the Personal Expense and Budget Analyzer."""

    def __init__(self, storage: ExpenseStorage | None = None) -> None:
        self.storage = storage or ExpenseStorage()
        self.expenses: list[Expense] = self.storage.load_expenses()
        self.budgets: dict[str, float] = self.storage.load_budgets()
        self._running = True
        self._actions = {
            "1": self.add_expense,
            "2": self.view_expenses,
            "3": self.delete_expense,
            "4": self.set_budget,
            "5": self.view_summary,
            "6": self.export_data,
            "0": self.exit_app,
        }

    def run(self) -> None:
        """Start the interactive menu loop."""
        print("Personal Expense and Budget Analyzer")
        while self._running:
            self._print_menu()
            choice = input("Select an option: ").strip()
            handler = self._actions.get(choice)
            if not handler:
                print("Invalid choice. Please select 0-6.")
                continue
            try:
                handler()
            except ExpenseTrackerError as exc:
                print(f"Error: {exc}")
            except ValueError as exc:
                print(f"Input error: {exc}")

    def _print_menu(self) -> None:
        print(
            "\n--- Menu ---\n"
            "1. Add Expense\n"
            "2. View Expenses\n"
            "3. Delete Expense\n"
            "4. Set Category Budget\n"
            "5. View Monthly Summary & Alerts\n"
            "6. Export CSV & Summary Report\n"
            "0. Exit"
        )

    def add_expense(self) -> None:
        """Prompt user for expense details and save."""
        category = input("Category (e.g., Food, Travel, Bills): ")
        amount = input("Amount: ")
        date = input("Date (YYYY-MM-DD, leave blank for today): ").strip()
        description = input("Description (optional): ")
        expense = Expense(
            category=category,
            amount=float(amount),
            date=date or None,
            description=description,
        )
        self.expenses.append(expense)
        self.storage.save_expenses(self.expenses)
        print(f"Added: {expense}")
        for alert in analytics.check_budget_alerts(self.expenses, self.budgets):
            if expense.category in alert:
                print(f"Alert: {alert}")

    def view_expenses(self) -> None:
        """Display recorded expenses, optionally filtered by category."""
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        cat_filter = input("Filter by category (leave blank for all): ").strip().title()
        items = (
            [e for e in self.expenses if e.category == cat_filter]
            if cat_filter
            else self.expenses
        )
        if not items:
            print(f"No expenses found for category '{cat_filter}'.")
            return
        for exp in sorted(items, key=lambda e: e.date, reverse=True):
            print(exp)

    def delete_expense(self) -> None:
        """Delete an expense by its 8-character ID."""
        target_id = input("Enter expense ID to delete: ").strip()
        for idx, exp in enumerate(self.expenses):
            if exp.expense_id == target_id:
                removed = self.expenses.pop(idx)
                self.storage.save_expenses(self.expenses)
                print(f"Deleted: {removed}")
                return
        raise ExpenseNotFoundError(f"No expense found with ID '{target_id}'.")

    def set_budget(self) -> None:
        """Set or update a spending limit for a category."""
        category = input("Category name: ").strip().title()
        if not category:
            raise ValueError("Category cannot be empty.")
        limit = validate_amount(input("Monthly budget limit: "))
        self.budgets[category] = limit
        self.storage.save_budgets(self.budgets)
        print(f"Budget set: {category} -> {limit:.2f}")

    def view_summary(self) -> None:
        """Print monthly or all-time summary and top expenses."""
        month = input("Month (YYYY-MM, leave blank for all time): ").strip()
        print("\n" + analytics.format_summary_report(self.expenses, self.budgets, month))
        top = analytics.top_expenses(analytics.filter_by_month(self.expenses, month), 3)
        if top:
            print("\nTop Expenses:")
            for exp in top:
                print(f"  {exp}")

    def export_data(self) -> None:
        """Export expenses to CSV and summary to a text report."""
        csv_path = self.storage.export_csv(self.expenses)
        report_text = analytics.format_summary_report(self.expenses, self.budgets)
        txt_path = self.storage.export_report(report_text)
        print(f"Exported CSV to: {csv_path}")
        print(f"Exported report to: {txt_path}")

    def exit_app(self) -> None:
        """Exit the CLI loop."""
        self._running = False
        print("Goodbye.")
