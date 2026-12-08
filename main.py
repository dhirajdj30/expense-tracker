"""Entry point for Personal Expense and Budget Analyzer."""

from expense_tracker.cli import ExpenseCLI


def main() -> None:
    """Launch the expense tracker CLI."""
    ExpenseCLI().run()


if __name__ == "__main__":
    main()
