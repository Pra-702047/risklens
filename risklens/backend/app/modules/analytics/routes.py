from fastapi import APIRouter, Depends
from google.cloud.firestore import Client
from app.core.database import get_db
from app.modules.analytics import service
from app.modules.analytics.schemas import AnalyticsSummary, HeatmapPoint

router = APIRouter()


@router.get("/summary", response_model=AnalyticsSummary)
def summary(db: Client = Depends(get_db)):
    return service.get_summary(db)


@router.get("/heatmap", response_model=list[HeatmapPoint])
def heatmap(db: Client = Depends(get_db)):
    return service.get_heatmap_points(db)
