from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime


class NotificationOut(BaseModel):
    id: str
    type: str
    payload: Any
    sent_at: datetime
    read_at: Optional[datetime]
