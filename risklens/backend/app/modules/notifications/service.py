"""FCM/SMS/email dispatch. Notification record always written to Firestore for in-app history."""
import uuid, datetime
from google.cloud.firestore import Client

NOTIFICATIONS_COLLECTION = "notifications"


def send_notification(db: Client, user_id: str, notif_type: str, payload: dict) -> dict:
    notif_id = str(uuid.uuid4())
    notification = {
        "id": notif_id,
        "user_id": user_id,
        "type": notif_type,
        "payload": payload,
        "sent_at": datetime.datetime.utcnow().isoformat(),
        "read_at": None,
    }
    db.collection(NOTIFICATIONS_COLLECTION).document(notif_id).set(notification)
    # TODO: dispatch via Firebase Cloud Messaging using the user's registered device token
    return notification


def list_notifications(db: Client, user_id: str) -> list:
    docs = db.collection(NOTIFICATIONS_COLLECTION).where("user_id", "==", user_id).stream()
    return [d.to_dict() for d in docs]
