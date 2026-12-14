from pydantic import BaseModel
from datetime import datetime


class SLAOut(BaseModel):
    id: str
    assignment_id: str
    deadline: datetime
    breached: bool
