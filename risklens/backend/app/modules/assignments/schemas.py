from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AssignmentOut(BaseModel):
    id: str
    incident_id: str
    officer_id: str
    assigned_at: datetime
    accepted_at: Optional[datetime]
