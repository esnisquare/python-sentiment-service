from core.confidence_utils import compute_confidence
from core.scoring import classify_score, score_keywords

LEGACY_POSITIVE_KEYWORDS = ["good", "love"]
LEGACY_NEGATIVE_KEYWORDS = ["bad", "hate"]


def analyze_sentiment(text: str) -> dict:
    """A dummy sentiment analyzer kept for backwards compatibility."""
    if not text:
        raise ValueError("Empty text")

    sentiment = classify_score(
        score_keywords(text, LEGACY_POSITIVE_KEYWORDS, LEGACY_NEGATIVE_KEYWORDS)
    )
    return {"sentiment": sentiment, "confidence": compute_confidence(sentiment)}
