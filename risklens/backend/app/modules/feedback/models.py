"""Feedback document schema (Firestore collection: `feedback`)."""
from pydantic import BaseModel
from typing import Optional, Literal


class FeedbackDoc(BaseModel):
    id: str
    complaint_id: str
    satisfaction: Literal["satisfied", "partial", "not_satisfied"]
    rating: Optional[int] = None
    comment: Optional[str] = None
