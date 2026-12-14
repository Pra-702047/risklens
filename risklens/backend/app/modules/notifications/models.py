"""Notification document schema (Firestore collection: `notifications`)."""
from pydantic import BaseModel
from typing import Optional, Any
import datetime


class NotificationDoc(BaseModel):
    id: str
    user_id: str
    type: str          # e.g. "status_update", "sla_warning", "feedback_request"
    payload: Any
    sent_at: datetime.datetime = datetime.datetime.utcnow()
    read_at: Optional[datetime.datetime] = None
