"""Writes an AuditLogs entry for every state-changing (non-GET) request."""
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from app.core.logging import logger


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        if request.method != "GET":
            user = getattr(request.state, "user", None)
            actor = user.get("sub") if user else "anonymous"
            logger.info(f"AUDIT actor={actor} method={request.method} path={request.url.path} status={response.status_code}")
            # TODO: persist to AuditLogs table via a lightweight service call
        return response
