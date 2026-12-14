"""
Complaint document schema (Firestore collection: `complaints`).
Evidence is stored as a `evidence` subcollection under each complaint
document rather than a separate joined table.
"""
from pydantic import BaseModel
from typing import Optional, Literal
import datetime

ComplaintStatus = Literal[
    "submitted", "ai_verified", "assigned", "in_progress",
    "resolved", "closed", "reopened"
]


class ComplaintDoc(BaseModel):
    id: str
    ticket_id: str
    user_id: str
    category: Optional[str] = None
    subcategory: Optional[str] = None
    description: Optional[str] = None
    lat: float
    lng: float
    ward_id: Optional[str] = None
    status: ComplaintStatus = "submitted"
    ai_confidence: Optional[float] = None
    created_at: datetime.datetime = datetime.datetime.utcnow()


class EvidenceDoc(BaseModel):
    id: str
    type: Literal["photo", "video", "audio"]
    file_url: str
    captured_at: datetime.datetime = datetime.datetime.utcnow()
