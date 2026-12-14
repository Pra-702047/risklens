"""
Aggregation queries and heatmap data, computed by reading Firestore collections.
Firestore has no server-side GROUP BY, so aggregation happens client-side (in Python)
over the fetched document set -- acceptable at MVP data volume; a scheduled
aggregation job writing pre-computed summary docs is the V2 path once volume grows.
"""
from google.cloud.firestore import Client
from collections import Counter

COMPLAINTS_COLLECTION = "complaints"
INCIDENTS_COLLECTION = "incidents"
SLA_COLLECTION = "sla"

SEVERITY_WEIGHT = {"P0": 1.0, "P1": 0.75, "P2": 0.5, "P3": 0.25}


def get_summary(db: Client) -> dict:
    complaints = [d.to_dict() for d in db.collection(COMPLAINTS_COLLECTION).stream()]
    sla_docs = [d.to_dict() for d in db.collection(SLA_COLLECTION).stream()]

    category_breakdown = dict(Counter(c.get("category") for c in complaints if c.get("category")))
    resolved = sum(1 for c in complaints if c["status"] in ("resolved", "closed"))

    return {
        "total_complaints": len(complaints),
        "open_complaints": len(complaints) - resolved,
        "resolved_complaints": resolved,
        "sla_breached": sum(1 for s in sla_docs if s.get("breached")),
        "category_breakdown": category_breakdown,
    }


def get_heatmap_points(db: Client) -> list:
    incidents = [d.to_dict() for d in db.collection(INCIDENTS_COLLECTION).stream()]
    return [
        {"lat": i["lat"], "lng": i["lng"], "weight": SEVERITY_WEIGHT.get(i["severity"], 0.3)}
        for i in incidents
    ]
