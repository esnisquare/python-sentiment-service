# Global config values shared across modules

SERVICE_NAME = "python-sentiment-service"
DEFAULT_CONFIDENCE = 0.5
POSITIVE_KEYWORDS = ["good", "love", "amazing", "great", "happy"]
NEGATIVE_KEYWORDS = ["bad", "hate", "terrible", "sad", "angry"]
CONFIDENCE_BY_SENTIMENT = {
    "positive": 0.9,
    "negative": 0.85,
    "neutral": DEFAULT_CONFIDENCE,
}
