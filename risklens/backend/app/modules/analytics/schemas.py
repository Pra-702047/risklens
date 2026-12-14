from pydantic import BaseModel
from typing import Dict


class AnalyticsSummary(BaseModel):
    total_complaints: int
    open_complaints: int
    resolved_complaints: int
    sla_breached: int
    category_breakdown: Dict[str, int]


class HeatmapPoint(BaseModel):
    lat: float
    lng: float
    weight: float   # severity-weighted density
