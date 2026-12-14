"""Before/after field-action logging and the resolve flow, backed by Firestore."""
import uuid, datetime
from google.cloud.firestore import Client

ACTIONS_COLLECTION = "actions"
RESOLUTIONS_COLLECTION = "resolutions"
INCIDENTS_COLLECTION = "incidents"


def log_action(db: Client, assignment_id: str, data: dict) -> dict:
    action_id = str(uuid.uuid4())
    action = {
        "id": action_id,
        "assignment_id": assignment_id,
        "note": data.get("note"),
        "before_photo_url": data.get("before_photo_url"),
        "after_photo_url": data.get("after_photo_url"),
        "at": datetime.datetime.utcnow().isoformat(),
    }
    db.collection(ACTIONS_COLLECTION).document(action_id).set(action)
    return action


def resolve_incident(db: Client, incident_id: str, data: dict) -> dict:
    resolution_id = str(uuid.uuid4())
    resolution = {
        "id": resolution_id,
        "incident_id": incident_id,
        "verified_by_user_id": None,
        "verified_at": None,
        "method": "officer_reported",
    }
    db.collection(RESOLUTIONS_COLLECTION).document(resolution_id).set(resolution)
    db.collection(INCIDENTS_COLLECTION).document(incident_id).update({"status": "resolved"})
    return resolution
