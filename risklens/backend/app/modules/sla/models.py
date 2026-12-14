"""SLA and Escalation document schemas (Firestore collections: `sla`, `escalations`)."""
from pydantic import BaseModel
from typing import Optional
import datetime


class SLADoc(BaseModel):
    id: str
    assignment_id: str
    deadline: datetime.datetime
    warning_at: datetime.datetime
    breached: bool = False


class EscalationDoc(BaseModel):
    id: str
    assignment_id: str
    level: int
    escalated_to_officer_id: str
    at: datetime.datetime = datetime.datetime.utcnow()
