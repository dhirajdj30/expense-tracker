"""Custom exception classes for input and budget validation."""


class ExpenseTrackerError(Exception):
    """Base exception for all expense tracker errors."""


class InvalidAmountError(ExpenseTrackerError):
    """Raised when an expense or budget amount is not a positive number."""


class InvalidDateError(ExpenseTrackerError):
    """Raised when a date string does not match YYYY-MM-DD."""


class ExpenseNotFoundError(ExpenseTrackerError):
    """Raised when an expense ID does not exist."""


class BudgetExceededError(ExpenseTrackerError):
    """Raised when a category budget limit is exceeded."""
