from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.sla import service

router = APIRouter()


@router.post("/check-breaches")
def run_breach_check(db: Client = Depends(get_db)):
    service.check_and_escalate(db)
    return {"status": "checked"}
