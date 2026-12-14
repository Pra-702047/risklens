"""SLA deadline computation, breach detection, and escalation, backed by Firestore."""
import uuid, datetime
from google.cloud.firestore import Client

SLA_COLLECTION = "sla"
ESCALATIONS_COLLECTION = "escalations"

SLA_WINDOWS_MINUTES = {"P0": 30, "P1": 240, "P2": 1440 * 3, "P3": 1440 * 7}


def start_sla(db: Client, assignment: dict, severity: str) -> dict:
    window = SLA_WINDOWS_MINUTES.get(severity, SLA_WINDOWS_MINUTES["P2"])
    now = datetime.datetime.utcnow()
    deadline = now + datetime.timedelta(minutes=window)
    warning_at = now + datetime.timedelta(minutes=window * 0.75)

    sla_id = str(uuid.uuid4())
    sla = {
        "id": sla_id,
        "assignment_id": assignment["id"],
        "deadline": deadline.isoformat(),
        "warning_at": warning_at.isoformat(),
        "breached": False,
    }
    db.collection(SLA_COLLECTION).document(sla_id).set(sla)
    return sla


def check_and_escalate(db: Client):
    """Run periodically (cron/background task) to flag breaches and escalate."""
    now = datetime.datetime.utcnow().isoformat()
    breached_docs = db.collection(SLA_COLLECTION).where("deadline", "<", now).where("breached", "==", False).stream()
    for doc in breached_docs:
        sla = doc.to_dict()
        db.collection(SLA_COLLECTION).document(sla["id"]).update({"breached": True})
        escalation_id = str(uuid.uuid4())
        db.collection(ESCALATIONS_COLLECTION).document(escalation_id).set({
            "id": escalation_id,
            "assignment_id": sla["assignment_id"],
            "level": 2,
            "escalated_to_officer_id": None,  # TODO: resolve senior officer for the zone
            "at": datetime.datetime.utcnow().isoformat(),
        })
