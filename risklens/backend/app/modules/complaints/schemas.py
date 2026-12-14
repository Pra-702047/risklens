from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ComplaintCreate(BaseModel):
    description: Optional[str] = None
    lat: float
    lng: float
    category_hint: Optional[str] = None   # citizen-selected, AI may override


class EvidenceOut(BaseModel):
    id: str
    type: str
    file_url: str


class ComplaintOut(BaseModel):
    id: str
    ticket_id: str
    category: Optional[str]
    subcategory: Optional[str]
    status: str
    ai_confidence: Optional[float]
    lat: float
    lng: float
    created_at: datetime
    evidence: List[EvidenceOut] = []


class FeedbackCreate(BaseModel):
    satisfaction: str   # satisfied | partial | not_satisfied
    rating: Optional[int] = None
    comment: Optional[str] = None
