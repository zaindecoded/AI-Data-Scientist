class AppError(Exception):
    """Base application exception."""


class DatasetError(AppError):
    """Raised when a dataset fails validation."""


class ModelTrainingError(AppError):
    """Raised when model training fails."""
