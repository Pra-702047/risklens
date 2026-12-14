"""
Seeds a small simulated complaint dataset near real Nagpur chowk coordinates,
used to populate the heatmap for the hackathon demo when no real NMC/Police
data is available. Clearly labeled as simulated -- see docs/demo-script.md
for how to disclose this honestly during judging.
Run: python seed_demo_complaints.py
"""
import firebase_admin
from firebase_admin import credentials, firestore
import os, uuid, datetime, random

cred = credentials.Certificate(os.getenv("FIREBASE_CREDENTIALS_PATH", "../../firebase-service-account.json"))
firebase_admin.initialize_app(cred)
db = firestore.client()

NAGPUR_CHOWKS = [
    {"name": "Variety Square", "lat": 21.1499, "lng": 79.0806},
    {"name": "Automotive Square", "lat": 21.1350, "lng": 79.0850},
    {"name": "LIC Square", "lat": 21.1520, "lng": 79.0880},
    {"name": "Kadbi Chowk", "lat": 21.1650, "lng": 79.0950},
]

CATEGORIES = ["accident", "illegal_parking", "rash_driving", "road_damage", "waterlogging"]

for i in range(20):
    chowk = random.choice(NAGPUR_CHOWKS)
    complaint_id = str(uuid.uuid4())
    db.collection("complaints").document(complaint_id).set({
        "id": complaint_id,
        "ticket_id": f"RL-2026-DEMO{i:03d}",
        "user_id": "demo-user",
        "category": random.choice(CATEGORIES),
        "lat": chowk["lat"] + random.uniform(-0.002, 0.002),
        "lng": chowk["lng"] + random.uniform(-0.002, 0.002),
        "status": random.choice(["submitted", "assigned", "resolved"]),
        "ai_confidence": round(random.uniform(0.6, 0.95), 2),
        "created_at": datetime.datetime.utcnow().isoformat(),
    })

print("Seeded 20 simulated demo complaints around known Nagpur chowks.")
