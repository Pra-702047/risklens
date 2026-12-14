"""Custom exception classes and FastAPI exception handlers."""
from fastapi import Request
from fastapi.responses import JSONResponse


class RiskLensError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code


class NotFoundError(RiskLensError):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, status_code=404)


class PermissionDeniedError(RiskLensError):
    def __init__(self, message: str = "Permission denied"):
        super().__init__(message, status_code=403)


async def risklens_exception_handler(request: Request, exc: RiskLensError):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})
