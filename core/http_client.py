import logging

import httpx

logger = logging.getLogger(__name__)

QUOTE_URL = "https://api.quotable.io/random"


async def fetch_external_quote() -> str:
    """
    Fetch a random quote from a public API.
    This simulates a third-party dependency used for enrichment.
    """
    try:
        async with httpx.AsyncClient(timeout=3.0, follow_redirects=False) as client:
            resp = await client.get(QUOTE_URL)
            if resp.status_code == 200:
                content = resp.json().get("content", "")
                return content if isinstance(content, str) else ""
            logger.warning("Quote service returned status %s", resp.status_code)
            return ""
    except Exception:
        logger.exception("Quote service request failed")
        return ""
