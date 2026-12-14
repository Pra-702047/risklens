"""Shared input validators, and the require_role FastAPI dependency for per-route RBAC."""
from fastapi import Request, HTTPException


def require_role(*allowed_roles):
    def dependency(request: Request):
        user = getattr(request.state, "user", None)
        if not user or user.get("role") not in allowed_roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return user
    return dependency
