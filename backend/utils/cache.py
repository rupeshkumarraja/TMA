import json
import redis

try:
    _r = redis.Redis(host="localhost", port=6379, decode_responses=True)
    _r.ping()
except Exception:
    _r = None  # app still works without Redis, just uncached


def cached(key, ttl, producer):
    """Return JSON-serialisable data from Redis, else compute and store with expiry."""
    if _r:
        hit = _r.get(key)
        if hit:
            return json.loads(hit)
    data = producer()
    if _r:
        _r.setex(key, ttl, json.dumps(data))
    return data


def invalidate(prefix="treks:"):
    if _r:
        for k in _r.scan_iter(prefix + "*"):
            _r.delete(k)
