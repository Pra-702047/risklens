from fastapi import APIRouter, Depends, Request
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.notifications import service
from app.modules.notifications.schemas import NotificationOut

router = APIRouter()


@router.get("", response_model=list[NotificationOut])
def list_my_notifications(request: Request, db: Client = Depends(get_db)):
    user = request.state.user
    return service.list_notifications(db, user["sub"])
