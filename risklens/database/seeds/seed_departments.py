"""Seeds the `departments` collection. Run: python seed_departments.py"""
import firebase_admin
from firebase_admin import credentials, firestore
import os

cred = credentials.Certificate(os.getenv("FIREBASE_CREDENTIALS_PATH", "../../firebase-service-account.json"))
firebase_admin.initialize_app(cred)
db = firestore.client()

DEPARTMENTS = [
    {"id": "dept-traffic-police", "name": "Nagpur Traffic Police", "jurisdiction_type": "traffic_police"},
    {"id": "dept-nmc", "name": "Nagpur Municipal Corporation", "jurisdiction_type": "nmc"},
    {"id": "dept-sanitation", "name": "NMC Sanitation Department", "jurisdiction_type": "sanitation"},
    {"id": "dept-water", "name": "NMC Water Department", "jurisdiction_type": "water_department"},
]

for dept in DEPARTMENTS:
    db.collection("departments").document(dept["id"]).set(dept)

print(f"Seeded {len(DEPARTMENTS)} departments.")
