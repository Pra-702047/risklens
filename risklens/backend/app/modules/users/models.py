"""
User document schema (Firestore collection: `users`).
Firestore is schemaless -- this Pydantic model documents the expected
shape of a user document and is used for validation on read/write,
replacing the old SQLAlchemy ORM model.
"""
from pydantic import BaseModel
from typing import Literal
import datetime


class UserDoc(BaseModel):
    id: str                      # Firestore doc ID (uuid4 string)
    name: str
    phone: str
    role: Literal["citizen", "officer", "zonal_admin", "super_admin"] = "citizen"
    created_at: datetime.datetime = datetime.datetime.utcnow()
