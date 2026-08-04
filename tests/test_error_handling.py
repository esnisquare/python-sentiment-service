import httpx
import pytest
from fastapi.testclient import TestClient

import app as app_module
from app import NO_QUOTE_PLACEHOLDER, app
from core.errors import InvalidTextError, QuoteUnavailableError
from core.http_client import fetch_external_quote
from core.sentiment_engine import analyze_sentiment_pipeline
from repository.cache_repository import _CACHE

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_cache():
    _CACHE.clear()
    yield
    _CACHE.clear()


@pytest.fixture
def quote_transport(monkeypatch):
    def install(handler):
        real_client = httpx.AsyncClient

        def factory(*args, **kwargs):
            kwargs["transport"] = httpx.MockTransport(handler)
            return real_client(*args, **kwargs)

        monkeypatch.setattr(httpx, "AsyncClient", factory)

    return install


def test_blank_text_is_rejected_instead_of_reported_as_neutral():
    with pytest.raises(InvalidTextError):
        analyze_sentiment_pipeline("   ")

    assert client.post("/analyze", json={"text": "   "}).status_code == 422


@pytest.mark.parametrize(
    "handler",
    [
        lambda request: httpx.Response(500),
        lambda request: httpx.Response(200, text="not json"),
        lambda request: httpx.Response(200, json={"content": ""}),
        lambda request: httpx.Response(200, json=["unexpected"]),
    ],
)
@pytest.mark.anyio
async def test_quote_failures_raise(quote_transport, handler):
    quote_transport(handler)
    with pytest.raises(QuoteUnavailableError):
        await fetch_external_quote()


@pytest.mark.anyio
async def test_quote_request_error_raises(quote_transport):
    def handler(request):
        raise httpx.ConnectError("boom", request=request)

    quote_transport(handler)
    with pytest.raises(QuoteUnavailableError):
        await fetch_external_quote()


def test_analyze_degrades_gracefully_when_quote_unavailable(monkeypatch, caplog):
    async def failing_quote():
        raise QuoteUnavailableError("down")

    monkeypatch.setattr(app_module, "fetch_external_quote", failing_quote)

    with caplog.at_level("WARNING"):
        resp = client.post("/analyze", json={"text": "what a great day"})

    assert resp.status_code == 200
    assert resp.json()["quote_snippet"] == NO_QUOTE_PLACEHOLDER
    assert "Quote enrichment failed" in caplog.text


def test_unexpected_errors_are_not_reported_as_client_errors(monkeypatch):
    def boom(text):
        raise RuntimeError("engine exploded")

    monkeypatch.setattr(app_module, "analyze_sentiment_pipeline", boom)

    with pytest.raises(RuntimeError):
        client.post("/analyze", json={"text": "hello"})


@pytest.fixture
def anyio_backend():
    return "asyncio"
