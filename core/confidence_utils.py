from config import DEFAULT_CONFIDENCE

_CONFIDENCE_BY_SENTIMENT = {
    "neutral": DEFAULT_CONFIDENCE,
    "positive": 0.9,
    "negative": 0.85,
}


def compute_confidence(sentiment: str) -> float:
    """Compute confidence value based on sentiment strength.

    Raises:
        ValueError: if the sentiment label is unknown.
    """
    try:
        return _CONFIDENCE_BY_SENTIMENT[sentiment]
    except KeyError as exc:
        raise ValueError(f"Unknown sentiment label: {sentiment!r}") from exc
