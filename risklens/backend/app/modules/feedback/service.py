"""Records citizen feedback and reopens the complaint if not satisfied."""
import uuid
from google.cloud.firestore import Client

FEEDBACK_COLLECTION = "feedback"
COMPLAINTS_COLLECTION = "complaints"


def record_feedback(db: Client, complaint_id: str, data: dict) -> dict:
    feedback_id = str(uuid.uuid4())
    feedback = {
        "id": feedback_id,
        "complaint_id": complaint_id,
        "satisfaction": data["satisfaction"],
        "rating": data.get("rating"),
        "comment": data.get("comment"),
    }
    db.collection(FEEDBACK_COLLECTION).document(feedback_id).set(feedback)

    if data["satisfaction"] == "not_satisfied":
        db.collection(COMPLAINTS_COLLECTION).document(complaint_id).update({"status": "reopened"})
    else:
        db.collection(COMPLAINTS_COLLECTION).document(complaint_id).update({"status": "closed"})

    return feedback
