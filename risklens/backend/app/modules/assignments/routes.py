from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.assignments import service
from app.modules.assignments.schemas import AssignmentOut

router = APIRouter()


@router.post("/{assignment_id}/accept", response_model=AssignmentOut)
def accept_assignment(assignment_id: str, db: Client = Depends(get_db)):
    return service.accept_assignment(db, assignment_id)
