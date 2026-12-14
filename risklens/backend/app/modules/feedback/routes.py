from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.feedback import service
from app.modules.feedback.schemas import FeedbackOut

router = APIRouter()


@router.get("/{complaint_id}/feedback", response_model=FeedbackOut)
def get_feedback(complaint_id: str, db: Client = Depends(get_db)):
    docs = list(db.collection("feedback").where("complaint_id", "==", complaint_id).limit(1).stream())
    return docs[0].to_dict() if docs else None
