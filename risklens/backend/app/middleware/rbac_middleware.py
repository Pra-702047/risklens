"""
Role-based route guarding.
Real rule enforcement happens per-route via a `require_role` dependency
(see app/utils/validators.py); this middleware only blocks obviously
unauthenticated access to non-public, role-restricted path prefixes.
"""
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

ADMIN_PREFIXES = ("/routing-rules", "/sla-rules")
OFFICER_PREFIXES = ("/assignments", "/incidents")


class RBACMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        user = getattr(request.state, "user", None)
        path = request.url.path

        if path.startswith(ADMIN_PREFIXES) and (not user or user.get("role") not in ("admin", "zonal_admin")):
            if request.method != "GET":
                return JSONResponse(status_code=403, content={"detail": "Admin access required"})

        return await call_next(request)
