"""Basic in-memory rate limiting, applied especially to complaint submission."""
import time
from collections import defaultdict
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

WINDOW_SECONDS = 60
MAX_REQUESTS = 20
_hits = defaultdict(list)


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        now = time.time()
        _hits[client_ip] = [t for t in _hits[client_ip] if now - t < WINDOW_SECONDS]

        if len(_hits[client_ip]) >= MAX_REQUESTS:
            return JSONResponse(status_code=429, content={"detail": "Too many requests"})

        _hits[client_ip].append(now)
        return await call_next(request)
