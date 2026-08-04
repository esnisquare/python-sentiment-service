import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from config import SERVICE_NAME
from core.errors import InvalidTextError, QuoteUnavailableError, SentimentServiceError
from core.http_client import fetch_external_quote
from core.sentiment_engine import analyze_sentiment_pipeline
from models.request_response import SentimentResult, TextRequest
from repository.cache_repository import get_from_cache, save_to_cache

logger = logging.getLogger(__name__)

app = FastAPI(title=SERVICE_NAME)

NO_QUOTE_PLACEHOLDER = "No quote available"
QUOTE_SNIPPET_MAX_LENGTH = 50


@app.exception_handler(SentimentServiceError)
async def sentiment_service_error_handler(request: Request, exc: SentimentServiceError) -> JSONResponse:
    """Return a 500 for service errors that reached the transport layer unhandled."""
    logger.exception("Unhandled service error on %s %s", request.method, request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=SentimentResult)
async def analyze(req: TextRequest):
    """Perform cached multi-step sentiment analysis with external API enrichment."""
    cached = get_from_cache(req.text)
    if cached:
        return SentimentResult(**cached)

    try:
        result = analyze_sentiment_pipeline(req.text)
    except InvalidTextError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    result["source"] = SERVICE_NAME
    result["quote_snippet"] = await _quote_snippet()

    save_to_cache(req.text, result)
    return SentimentResult(**result)


async def _quote_snippet() -> str:
    """Return a quote snippet, falling back to a placeholder if enrichment fails."""
    try:
        quote = await fetch_external_quote()
    except QuoteUnavailableError:
        logger.warning("Quote enrichment failed; continuing without a quote", exc_info=True)
        return NO_QUOTE_PLACEHOLDER

    if len(quote) > QUOTE_SNIPPET_MAX_LENGTH:
        return quote[:QUOTE_SNIPPET_MAX_LENGTH] + "..."
    return quote
