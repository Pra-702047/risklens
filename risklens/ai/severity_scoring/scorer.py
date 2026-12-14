"""
Weighted severity formula -- transparent, not a black-box model.
See docs/architecture.md for the full rationale.

severity_score =
    (emergency_keyword_flag x 40) +
    (location_risk_weight x 20) +
    (evidence_confidence x 15) +
    (reporter_cluster_size x 15) +
    (time_of_day_risk x 10)
"""
import datetime

EMERGENCY_KEYWORDS = ["accident", "fire", "blood", "unconscious", "aag", "khoon"]


def emergency_keyword_flag(description: str) -> float:
    if not description:
        return 0.0
    lowered = description.lower()
    return 1.0 if any(kw in lowered for kw in EMERGENCY_KEYWORDS) else 0.0


def location_risk_weight(complaint: dict) -> float:
    # TODO: look up historical complaint density for this zone/chowk
    return 0.5


def evidence_confidence(complaint: dict) -> float:
    return 1.0 if complaint.get("evidence") else 0.3


def reporter_cluster_size(complaint: dict) -> float:
    # TODO: use actual cluster size once duplicate detection has run
    return 0.2


def time_of_day_risk() -> float:
    hour = datetime.datetime.utcnow().hour
    return 1.0 if hour in range(7, 9) or hour in range(17, 20) else 0.3


def compute_severity(complaint: dict, category: str, confidence: float):
    score = (
        emergency_keyword_flag(complaint.get("description", "")) * 40
        + location_risk_weight(complaint) * 20
        + evidence_confidence(complaint) * 15
        + reporter_cluster_size(complaint) * 15
        + time_of_day_risk() * 10
    )

    if score >= 80:
        tier = "P0"
    elif score >= 60:
        tier = "P1"
    elif score >= 35:
        tier = "P2"
    else:
        tier = "P3"

    return score, tier
