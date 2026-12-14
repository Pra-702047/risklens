from fastapi import APIRouter, Depends, Query
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.incidents import service
from app.modules.incidents.schemas import IncidentOut

router = APIRouter()


@router.get("", response_model=list[IncidentOut])
def list_incidents(status: str = Query(None), priority: str = Query(None), db: Client = Depends(get_db)):
    return service.list_incidents(db, status, priority)
