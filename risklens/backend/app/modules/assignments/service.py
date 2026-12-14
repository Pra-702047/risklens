"""Workload-based officer assignment within the routed department/zone, backed by Firestore."""
import uuid, datetime
from google.cloud.firestore import Client

OFFICERS_COLLECTION = "officers"
ASSIGNMENTS_COLLECTION = "assignments"


def pick_least_loaded_officer(db: Client, department_id: str, zone_id: str = None):
    query = db.collection(OFFICERS_COLLECTION).where("department_id", "==", department_id)
    if zone_id:
        query = query.where("zone_id", "==", zone_id)

    # Firestore has no native "order by then pick min" across a filtered set at scale,
    # so for MVP volume we fetch the small candidate set and sort in Python.
    officers = [d.to_dict() | {"_doc_id": d.id} for d in query.stream()]
    if not officers:
        return None
    return min(officers, key=lambda o: o.get("workload_count", 0))


def assign_officer(db: Client, complaint: dict, department: dict, zone: dict):
    officer = pick_least_loaded_officer(db, department["id"], zone["id"] if zone else None)
    if not officer:
        return None

    from app.modules.incidents.service import cluster_complaint
    incident = cluster_complaint(db, complaint, severity="P2")  # severity set upstream by AI

    assignment_id = str(uuid.uuid4())
    assignment = {
        "id": assignment_id,
        "incident_id": incident["id"],
        "officer_id": officer["id"],
        "assigned_at": datetime.datetime.utcnow().isoformat(),
        "accepted_at": None,
    }
    db.collection(ASSIGNMENTS_COLLECTION).document(assignment_id).set(assignment)
    db.collection(OFFICERS_COLLECTION).document(officer["_doc_id"]).update({
        "workload_count": officer.get("workload_count", 0) + 1
    })
    return assignment


def accept_assignment(db: Client, assignment_id: str) -> dict:
    doc_ref = db.collection(ASSIGNMENTS_COLLECTION).document(assignment_id)
    doc_ref.update({"accepted_at": datetime.datetime.utcnow().isoformat()})
    return doc_ref.get().to_dict()
