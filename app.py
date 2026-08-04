import logging
import secrets

from fastapi import Depends, FastAPI, Header, HTTPException
from models.request_response import TextRequest, SentimentResult
from core.sentiment_engine import analyze_sentiment_pipeline
from repository.cache_repository import get_from_cache, save_to_cache
from core.http_client import fetch_external_quote
from config import API_KEY, SERVICE_NAME

logger = logging.getLogger(__name__)

app = FastAPI(title=SERVICE_NAME)


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """Enforce API key authentication when an API_KEY is configured."""
    if API_KEY is None:
        return
    if x_api_key is None or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze", response_model=SentimentResult, dependencies=[Depends(require_api_key)])
async def analyze(req: TextRequest):
    """Perform cached multi-step sentiment analysis with external API enrichment."""
    try:
        cached = get_from_cache(req.text)
        if cached:
            return SentimentResult(**cached)

        # Step 1: sentiment analysis
        result = analyze_sentiment_pipeline(req.text)
        result["source"] = SERVICE_NAME

        # Step 2: fetch a quote asynchronously
        quote = await fetch_external_quote()
        if quote:
            # add quote snippet if available
            result["quote_snippet"] = quote[:50] + "..." if len(quote) > 50 else quote
        else:
            result["quote_snippet"] = "No quote available"

        # Step 3: cache result
        save_to_cache(req.text, result)
        return SentimentResult(**result)

    except Exception:
        logger.exception("Sentiment analysis failed")
        raise HTTPException(status_code=500, detail="Internal server error")
