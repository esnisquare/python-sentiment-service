# Global config values shared across modules

import os

SERVICE_NAME = "python-sentiment-service"
DEFAULT_CONFIDENCE = 0.5
POSITIVE_KEYWORDS = ["good", "love", "amazing", "great", "happy"]
NEGATIVE_KEYWORDS = ["bad", "hate", "terrible", "sad", "angry"]

MAX_TEXT_LENGTH = int(os.getenv("MAX_TEXT_LENGTH", "5000"))
CACHE_MAX_ENTRIES = int(os.getenv("CACHE_MAX_ENTRIES", "1000"))

# When set, /analyze requires a matching X-API-Key header.
API_KEY = os.getenv("API_KEY") or None
