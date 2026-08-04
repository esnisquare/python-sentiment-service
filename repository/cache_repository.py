import hashlib
from collections import OrderedDict

from config import CACHE_MAX_ENTRIES

# Bounded in-memory LRU cache keyed by a digest of the request text.
_CACHE: "OrderedDict[str, dict]" = OrderedDict()

def _cache_key(key: str) -> str:
    return hashlib.sha256(key.encode("utf-8")).hexdigest()

def get_from_cache(key: str) -> dict | None:
    """Retrieve cached sentiment result if exists."""
    digest = _cache_key(key)
    if digest not in _CACHE:
        return None
    _CACHE.move_to_end(digest)
    return _CACHE[digest]

def save_to_cache(key: str, value: dict) -> None:
    """Save sentiment result to cache, evicting the least recently used entry."""
    digest = _cache_key(key)
    _CACHE[digest] = value
    _CACHE.move_to_end(digest)
    while len(_CACHE) > CACHE_MAX_ENTRIES:
        _CACHE.popitem(last=False)
