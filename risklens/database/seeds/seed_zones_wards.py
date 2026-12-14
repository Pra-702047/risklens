"""
Seeds the `zones` collection with Nagpur zone boundaries.
NOTE: boundary_geojson values below are PLACEHOLDER polygons for local dev/demo --
real NMC zone boundaries should replace these before any real deployment.
Run: python seed_zones_wards.py
"""
import firebase_admin
from firebase_admin import credentials, firestore
import os

cred = credentials.Certificate(os.getenv("FIREBASE_CREDENTIALS_PATH", "../../firebase-service-account.json"))
firebase_admin.initialize_app(cred)
db = firestore.client()

# Placeholder small polygons around known Nagpur chowk coordinates for demo purposes.
ZONES = [
    {"id": "zone-dharampeth", "name": "NMC Zone 4 - Dharampeth", "boundary_geojson": None},
    {"id": "zone-sitabuldi", "name": "NMC Zone 2 - Sitabuldi", "boundary_geojson": None},
    {"id": "zone-mahal", "name": "NMC Zone 6 - Mahal", "boundary_geojson": None},
]

for zone in ZONES:
    db.collection("zones").document(zone["id"]).set(zone)

print(f"Seeded {len(ZONES)} zones (boundary_geojson placeholders -- fill in before production use).")
