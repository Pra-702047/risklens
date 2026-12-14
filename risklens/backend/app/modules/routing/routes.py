from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.routing.schemas import DepartmentOut

router = APIRouter()

DEPARTMENTS_COLLECTION = "departments"


@router.get("", response_model=list[DepartmentOut])
def list_departments(db: Client = Depends(get_db)):
    docs = db.collection(DEPARTMENTS_COLLECTION).stream()
    return [d.to_dict() for d in docs]
