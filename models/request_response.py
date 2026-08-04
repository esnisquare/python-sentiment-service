from pydantic import BaseModel, Field

from config import MAX_TEXT_LENGTH

class TextRequest(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_TEXT_LENGTH)

class SentimentResult(BaseModel):
    sentiment: str
    confidence: float
    source: str
    quote_snippet: str | None = None
