"""
PostGIS is replaced with a lightweight shapely-based point-in-polygon check
over GeoJSON boundaries stored directly on each Firestore zone/ward document.
Fine for Nagpur's zone/ward count (~10 zones, dozens of wards) -- if this
needs to scale to many more cities, geohash bucketing or a dedicated
geospatial index service would replace this approach.
"""
from google.cloud.firestore import Client
from shapely.geometry import Point, shape

ZONES_COLLECTION = "zones"
WARDS_COLLECTION = "wards"


def resolve_zone_for_point(db: Client, lat: float, lng: float) -> dict:
    point = Point(lng, lat)   # GeoJSON order is (lng, lat)
    zones = db.collection(ZONES_COLLECTION).stream()
    for doc in zones:
        zone = doc.to_dict()
        if zone.get("boundary_geojson"):
            polygon = shape(zone["boundary_geojson"])
            if polygon.contains(point):
                return zone
    return None   # falls back to unzoned/manual-review handling upstream


def resolve_ward_for_point(db: Client, lat: float, lng: float) -> dict:
    point = Point(lng, lat)
    wards = db.collection(WARDS_COLLECTION).stream()
    for doc in wards:
        ward = doc.to_dict()
        if ward.get("boundary_geojson"):
            polygon = shape(ward["boundary_geojson"])
            if polygon.contains(point):
                return ward
    return None
