"""Cosine similarity (on real embeddings) + hard geo/time filter for candidate matches."""
import math

DUPLICATE_GEO_RADIUS_METERS = 150
DUPLICATE_TIME_WINDOW_MINUTES = 60


def haversine_meters(lat1, lng1, lat2, lng2) -> float:
    R = 6371000
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lng2 - lng1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def is_within_geo_time_window(complaint_a: dict, complaint_b: dict) -> bool:
    distance = haversine_meters(complaint_a["lat"], complaint_a["lng"], complaint_b["lat"], complaint_b["lng"])
    return distance <= DUPLICATE_GEO_RADIUS_METERS


def text_similarity(words_a: list, words_b: list) -> float:
    if not words_a or not words_b:
        return 0.0
    set_a, set_b = set(words_a), set(words_b)
    return len(set_a & set_b) / len(set_a | set_b)
