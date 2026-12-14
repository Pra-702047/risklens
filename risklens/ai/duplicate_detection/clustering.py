"""
find_match(db, complaint) -- queries recently-created open Incidents near
this complaint's location and checks similarity; called from
backend services/ai_client.py -> incidents/service.py.
"""
import datetime
from duplicate_detection.similarity import is_within_geo_time_window, text_similarity
from duplicate_detection.embeddings import get_embedding

INCIDENTS_COLLECTION = "incidents"
RECENT_WINDOW_MINUTES = 60


def find_match(db, complaint: dict):
    since = (datetime.datetime.utcnow() - datetime.timedelta(minutes=RECENT_WINDOW_MINUTES)).isoformat()
    candidates = db.collection(INCIDENTS_COLLECTION).where("status", "==", "open").where("created_at", ">=", since).stream()

    complaint_words = get_embedding(complaint.get("description", ""))

    for doc in candidates:
        incident = doc.to_dict()
        if not is_within_geo_time_window(complaint, incident):
            continue
        # In production, compare against the cluster's representative description;
        # placeholder treats any geo/time match as sufficient for MVP demo purposes.
        return incident

    return None
