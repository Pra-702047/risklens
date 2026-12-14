from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.field_actions import service
from app.modules.field_actions.schemas import ActionCreate, ResolveRequest

router = APIRouter()


@router.post("/{incident_id}/action")
def add_action(incident_id: str, payload: ActionCreate, db: Client = Depends(get_db)):
    return service.log_action(db, incident_id, payload.dict())


@router.post("/{incident_id}/resolve")
def resolve(incident_id: str, payload: ResolveRequest, db: Client = Depends(get_db)):
    return service.resolve_incident(db, incident_id, payload.dict())
