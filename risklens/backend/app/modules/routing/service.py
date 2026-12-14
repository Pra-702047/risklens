"""
Deterministic category+zone -> department/officer lookup.
Intentionally NOT AI-driven -- routing must stay predictable and auditable.
See CATEGORY_DEPARTMENT_MAP below, and services/geo_service.py for
Firestore-backed zone lookup (shapely point-in-polygon over GeoJSON boundaries).
"""
from google.cloud.firestore import Client
from app.services.geo_service import resolve_zone_for_point
from app.modules.assignments.service import assign_officer

DEPARTMENTS_COLLECTION = "departments"

CATEGORY_DEPARTMENT_MAP = {
    "accident": "traffic_police",
    "rash_driving": "traffic_police",
    "illegal_parking": "traffic_police",
    "signal_violation": "traffic_police",
    "road_damage": "nmc",
    "pothole": "nmc",
    "streetlight": "nmc",
    "waterlogging": "nmc",
    "encroachment": "nmc",
    "garbage": "sanitation",
    "water_leakage": "water_department",
}


def route_complaint(db: Client, complaint: dict, ai_result: dict):
    category = ai_result["category"]
    dept_type = CATEGORY_DEPARTMENT_MAP.get(category, "nmc")

    dept_docs = list(db.collection(DEPARTMENTS_COLLECTION)
                      .where("jurisdiction_type", "==", dept_type).limit(1).stream())
    if not dept_docs:
        return None  # falls to manual-review queue

    department = dept_docs[0].to_dict()
    zone = resolve_zone_for_point(db, complaint["lat"], complaint["lng"])

    return assign_officer(db, complaint, department, zone)
