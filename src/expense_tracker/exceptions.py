class ExpenseTrackerError(Exception):
    """Base exception for expected expense tracker errors."""


class ValidationError(ExpenseTrackerError, ValueError):
    """Raised when expense data is invalid."""


class ExpenseNotFoundError(ExpenseTrackerError, LookupError):
    """Raised when an expense ID does not exist."""


class RepositoryError(ExpenseTrackerError):
    """Raised when expense data cannot be read or written."""
