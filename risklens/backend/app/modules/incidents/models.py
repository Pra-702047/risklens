"""
Incident document schema (Firestore collection: `incidents`).
Clusters one or more Complaint IDs referring to the same real-world event.
The many-to-many join table from the SQL design becomes a simple
`complaint_ids` array field on the Incident document.
"""
from pydantic import BaseModel
from typing import Optional, List
import datetime


class IncidentDoc(BaseModel):
    id: str
    cluster_confidence: Optional[float] = None
    lat: float
    lng: float
    severity: str                       # P0-P3
    department_id: Optional[str] = None
    status: str = "open"
    complaint_ids: List[str] = []
    created_at: datetime.datetime = datetime.datetime.utcnow()
