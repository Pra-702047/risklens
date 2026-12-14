from pydantic import BaseModel
from typing import Optional


class FeedbackOut(BaseModel):
    id: str
    complaint_id: str
    satisfaction: str
    rating: Optional[int]
    comment: Optional[str]
