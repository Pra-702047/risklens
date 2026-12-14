"""Verifies JWT on incoming requests, attaches user identity to request.state."""
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from app.core.security import decode_access_token

PUBLIC_PATHS = {"/health", "/auth/login", "/auth/verify-otp", "/docs", "/openapi.json"}


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path in PUBLIC_PATHS:
            return await call_next(request)

        auth_header = request.headers.get("Authorization", "")
        request.state.user = None
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ", 1)[1]
            try:
                payload = decode_access_token(token)
                request.state.user = payload
            except Exception:
                request.state.user = None
        return await call_next(request)
