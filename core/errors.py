class SentimentServiceError(Exception):
    """Base class for errors raised by this service."""


class InvalidTextError(SentimentServiceError):
    """Raised when the input text cannot be analyzed."""


class QuoteUnavailableError(SentimentServiceError):
    """Raised when the external quote service cannot be reached or returns bad data."""
