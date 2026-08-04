from config import CONFIDENCE_BY_SENTIMENT, DEFAULT_CONFIDENCE


def compute_confidence(sentiment: str) -> float:
    """Compute confidence value based on sentiment strength."""
    return CONFIDENCE_BY_SENTIMENT.get(sentiment, DEFAULT_CONFIDENCE)
