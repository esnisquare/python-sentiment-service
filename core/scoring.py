from typing import Sequence

from core.normalizer import clean_text


def score_keywords(
    text: str,
    positive_keywords: Sequence[str],
    negative_keywords: Sequence[str],
) -> int:
    """Score normalized text by counting positive and negative keyword hits."""
    normalized = clean_text(text)
    if not normalized:
        return 0

    score = 0
    for word in positive_keywords:
        if word in normalized:
            score += 1
    for word in negative_keywords:
        if word in normalized:
            score -= 1
    return score


def classify_score(score: int) -> str:
    """Map a keyword score to a sentiment label."""
    if score > 0:
        return "positive"
    if score < 0:
        return "negative"
    return "neutral"
