"""
Orchestrates the full submit pipeline against Firestore:
save complaint doc -> call AI gateway -> trigger routing -> start SLA.
This is the central coordination point described in the architecture doc.
"""
import uuid, datetime
from google.cloud.firestore import Client
from app.utils.id_generator import generate_ticket_id
from app.services.ai_client import classify_and_score
from app.modules.routing.service import route_complaint
from app.modules.sla.service import start_sla

COMPLAINTS_COLLECTION = "complaints"


def create_complaint(db: Client, user_id: str, data: dict) -> dict:
    complaint_id = str(uuid.uuid4())
    complaint = {
        "id": complaint_id,
        "ticket_id": generate_ticket_id(),
        "user_id": user_id,
        "description": data.get("description"),
        "lat": data["lat"],
        "lng": data["lng"],
        "status": "submitted",
        "category": None,
        "subcategory": None,
        "ai_confidence": None,
        "created_at": datetime.datetime.utcnow().isoformat(),
    }
    doc_ref = db.collection(COMPLAINTS_COLLECTION).document(complaint_id)
    doc_ref.set(complaint)

    ai_result = classify_and_score(complaint)
    complaint["category"] = ai_result["category"]
    complaint["subcategory"] = ai_result.get("subcategory")
    complaint["ai_confidence"] = ai_result["confidence"]
    complaint["status"] = "ai_verified"
    doc_ref.update({
        "category": complaint["category"],
        "subcategory": complaint["subcategory"],
        "ai_confidence": complaint["ai_confidence"],
        "status": complaint["status"],
    })

    assignment = route_complaint(db, complaint, ai_result)
    if assignment:
        complaint["status"] = "assigned"
        doc_ref.update({"status": "assigned"})
        start_sla(db, assignment, ai_result["severity"])

    complaint["evidence"] = []
    return complaint


def get_complaint(db: Client, complaint_id: str) -> dict:
    doc = db.collection(COMPLAINTS_COLLECTION).document(complaint_id).get()
    if not doc.exists:
        return None
    data = doc.to_dict()
    evidence_docs = db.collection(COMPLAINTS_COLLECTION).document(complaint_id).collection("evidence").stream()
    data["evidence"] = [e.to_dict() for e in evidence_docs]
    return data


def list_user_complaints(db: Client, user_id: str) -> list:
    docs = db.collection(COMPLAINTS_COLLECTION).where("user_id", "==", user_id).stream()
    return [d.to_dict() for d in docs]
