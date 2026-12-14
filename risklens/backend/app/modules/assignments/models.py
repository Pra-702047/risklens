"""Officer and Assignment document schemas (Firestore collections: `officers`, `assignments`)."""
from pydantic import BaseModel
from typing import Optional
import datetime


class OfficerDoc(BaseModel):
    id: str
    user_id: str
    department_id: str
    zone_id: Optional[str] = None
    workload_count: int = 0


class AssignmentDoc(BaseModel):
    id: str
    incident_id: str
    officer_id: str
    assigned_at: datetime.datetime = datetime.datetime.utcnow()
    accepted_at: Optional[datetime.datetime] = None
