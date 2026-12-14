from pydantic import BaseModel
from typing import Optional


class ActionCreate(BaseModel):
    note: Optional[str] = None
    before_photo_url: Optional[str] = None
    after_photo_url: Optional[str] = None


class ResolveRequest(BaseModel):
    after_photo_url: str
    note: Optional[str] = None
