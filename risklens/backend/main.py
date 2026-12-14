"""
RiskLens backend entrypoint.
Registers all module routers behind the middleware chain:
auth -> rbac -> rate_limit -> audit
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.middleware.auth_middleware import AuthMiddleware
from app.middleware.rbac_middleware import RBACMiddleware
from app.middleware.rate_limit_middleware import RateLimitMiddleware
from app.middleware.audit_middleware import AuditMiddleware

from app.modules.users.routes import router as users_router
from app.modules.complaints.routes import router as complaints_router
from app.modules.incidents.routes import router as incidents_router
from app.modules.routing.routes import router as routing_router
from app.modules.assignments.routes import router as assignments_router
from app.modules.sla.routes import router as sla_router
from app.modules.field_actions.routes import router as field_actions_router
from app.modules.feedback.routes import router as feedback_router
from app.modules.notifications.routes import router as notifications_router
from app.modules.analytics.routes import router as analytics_router

app = FastAPI(title="RiskLens API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(AuditMiddleware)
app.add_middleware(RateLimitMiddleware)
app.add_middleware(RBACMiddleware)
app.add_middleware(AuthMiddleware)

app.include_router(users_router, prefix="/auth", tags=["auth"])
app.include_router(complaints_router, prefix="/complaints", tags=["complaints"])
app.include_router(incidents_router, prefix="/incidents", tags=["incidents"])
app.include_router(routing_router, prefix="/routing-rules", tags=["routing"])
app.include_router(assignments_router, prefix="/assignments", tags=["assignments"])
app.include_router(sla_router, prefix="/sla-rules", tags=["sla"])
app.include_router(field_actions_router, prefix="/incidents", tags=["field-actions"])
app.include_router(feedback_router, prefix="/complaints", tags=["feedback"])
app.include_router(notifications_router, prefix="/notifications", tags=["notifications"])
app.include_router(analytics_router, prefix="/analytics", tags=["analytics"])


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "risklens-backend"}
