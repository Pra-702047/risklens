"""Action and Resolution document schemas (Firestore collections: `actions`, `resolutions`)."""
from pydantic import BaseModel
from typing import Optional
import datetime


class ActionDoc(BaseModel):
    id: str
    assignment_id: str
    note: Optional[str] = None
    before_photo_url: Optional[str] = None
    after_photo_url: Optional[str] = None
    at: datetime.datetime = datetime.datetime.utcnow()


class ResolutionDoc(BaseModel):
    id: str
    incident_id: str
    verified_by_user_id: Optional[str] = None
    verified_at: Optional[datetime.datetime] = None
    method: str = "officer_reported"   # officer_reported | supervisor_verified | ai_verified
