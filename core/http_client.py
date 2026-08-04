import httpx

from core.errors import QuoteUnavailableError

QUOTE_URL = "https://api.quotable.io/random"
QUOTE_TIMEOUT_SECONDS = 3.0


async def fetch_external_quote() -> str:
    """
    Fetch a random quote from a public API.

    Raises:
        QuoteUnavailableError: if the request fails, the response is not a
            success, or the payload does not contain a quote.
    """
    try:
        async with httpx.AsyncClient(timeout=QUOTE_TIMEOUT_SECONDS) as client:
            resp = await client.get(QUOTE_URL)
            resp.raise_for_status()
            data = resp.json()
    except httpx.HTTPStatusError as exc:
        raise QuoteUnavailableError(
            f"Quote service returned HTTP {exc.response.status_code}"
        ) from exc
    except httpx.HTTPError as exc:
        raise QuoteUnavailableError(f"Quote service request failed: {exc}") from exc
    except ValueError as exc:
        raise QuoteUnavailableError("Quote service returned a malformed body") from exc

    if not isinstance(data, dict):
        raise QuoteUnavailableError("Quote service returned an unexpected payload")

    content = data.get("content")
    if not isinstance(content, str) or not content.strip():
        raise QuoteUnavailableError("Quote service response contained no quote")

    return content
