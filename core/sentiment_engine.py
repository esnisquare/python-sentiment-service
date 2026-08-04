from config import POSITIVE_KEYWORDS, NEGATIVE_KEYWORDS
from core.confidence_utils import compute_confidence
from core.scoring import classify_score, score_keywords


def determine_sentiment(text: str) -> str:
    """Core sentiment determination logic."""
    return classify_score(score_keywords(text, POSITIVE_KEYWORDS, NEGATIVE_KEYWORDS))


def analyze_sentiment_pipeline(text: str) -> dict:
    """Complete multi-step sentiment analysis pipeline."""
    sentiment = determine_sentiment(text)
    return {
        "sentiment": sentiment,
        "confidence": compute_confidence(sentiment),
    }
