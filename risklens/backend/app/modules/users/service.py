"""Phone-OTP issuing/verification and JWT token creation, backed by Firestore `users` collection."""
import uuid, datetime
from google.cloud.firestore import Client
from app.core.security import create_access_token

USERS_COLLECTION = "users"


def issue_otp(db: Client, phone: str) -> str:
    # TODO: integrate real SMS OTP provider; returns a mock OTP for dev
    return "123456"


def verify_and_login(db: Client, phone: str, otp: str) -> str:
    # TODO: verify against stored hashed OTP
    users_ref = db.collection(USERS_COLLECTION)
    existing = list(users_ref.where("phone", "==", phone).limit(1).stream())

    if existing:
        user_doc = existing[0]
        user_id = user_doc.id
        role = user_doc.to_dict().get("role", "citizen")
    else:
        user_id = str(uuid.uuid4())
        role = "citizen"
        users_ref.document(user_id).set({
            "id": user_id,
            "name": "New User",
            "phone": phone,
            "role": role,
            "created_at": datetime.datetime.utcnow().isoformat(),
        })

    return create_access_token(subject=user_id, role=role)
