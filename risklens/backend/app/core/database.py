"""
Firebase Admin SDK initialization -- shared Firestore client used across all modules.
Replaces the old SQLAlchemy engine/session setup.

Collections (Firestore, top-level unless noted):
    users, complaints, evidence (subcollection of complaints),
    incidents, departments, zones, wards, officers, assignments,
    sla, escalations, actions, resolutions, feedback,
    notifications, audit_logs, ai_classifications
"""
import firebase_admin
from firebase_admin import credentials, firestore, storage
from app.core.config import settings

if not firebase_admin._apps:
    cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
    firebase_admin.initialize_app(cred, {
        "storageBucket": settings.FIREBASE_STORAGE_BUCKET,
    })

db = firestore.client()
bucket = storage.bucket()


def get_db():
    """FastAPI dependency -- returns the shared Firestore client."""
    return db
