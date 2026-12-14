from fastapi import APIRouter, Depends, Request
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.complaints import service
from app.modules.complaints.schemas import ComplaintCreate, ComplaintOut, FeedbackCreate
from app.modules.feedback.service import record_feedback

router = APIRouter()


@router.post("", response_model=ComplaintOut)
def submit_complaint(payload: ComplaintCreate, request: Request, db: Client = Depends(get_db)):
    user = request.state.user
    return service.create_complaint(db, user["sub"], payload.dict())


@router.get("", response_model=list[ComplaintOut])
def list_my_complaints(request: Request, db: Client = Depends(get_db)):
    user = request.state.user
    return service.list_user_complaints(db, user["sub"])


@router.get("/{complaint_id}", response_model=ComplaintOut)
def get_complaint(complaint_id: str, db: Client = Depends(get_db)):
    return service.get_complaint(db, complaint_id)


@router.post("/{complaint_id}/feedback")
def submit_feedback(complaint_id: str, payload: FeedbackCreate, db: Client = Depends(get_db)):
    return record_feedback(db, complaint_id, payload.dict())
