"""
Duplicate-detection orchestration: decides whether a new complaint joins
an existing open Incident nearby, or creates a new one.
Calls into ai/duplicate_detection via services/ai_client.py.
"""
import uuid, datetime
from google.cloud.firestore import Client
from app.services.ai_client import find_duplicate_cluster

INCIDENTS_COLLECTION = "incidents"


def cluster_complaint(db: Client, complaint: dict, severity: str) -> dict:
    match = find_duplicate_cluster(db, complaint)
    if match:
        doc_ref = db.collection(INCIDENTS_COLLECTION).document(match["id"])
        doc_ref.update({
            "complaint_ids": match["complaint_ids"] + [complaint["id"]],
        })
        match["complaint_ids"].append(complaint["id"])
        return match

    incident_id = str(uuid.uuid4())
    incident = {
        "id": incident_id,
        "lat": complaint["lat"],
        "lng": complaint["lng"],
        "severity": severity,
        "status": "open",
        "complaint_ids": [complaint["id"]],
        "created_at": datetime.datetime.utcnow().isoformat(),
    }
    db.collection(INCIDENTS_COLLECTION).document(incident_id).set(incident)
    return incident


def list_incidents(db: Client, status: str = None, priority: str = None) -> list:
    query = db.collection(INCIDENTS_COLLECTION)
    if status:
        query = query.where("status", "==", status)
    if priority:
        query = query.where("severity", "==", priority)
    return [d.to_dict() for d in query.stream()]
