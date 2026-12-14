from pydantic import BaseModel
from typing import Optional


class IncidentOut(BaseModel):
    id: str
    severity: str
    status: str
    lat: float
    lng: float
    department_id: Optional[str]
