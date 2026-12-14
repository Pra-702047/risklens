"""Generates the breakdown shown in the 'why this priority?' panel (citizen + officer UI)."""
from severity_scoring.scorer import (
    emergency_keyword_flag, location_risk_weight,
    evidence_confidence, reporter_cluster_size, time_of_day_risk,
)


def explain_severity(complaint: dict, category: str, confidence: float, score: float) -> dict:
    return {
        "emergency_keyword": emergency_keyword_flag(complaint.get("description", "")) * 40,
        "location_risk": location_risk_weight(complaint) * 20,
        "evidence_confidence": evidence_confidence(complaint) * 15,
        "reporter_cluster_size": reporter_cluster_size(complaint) * 15,
        "time_of_day_risk": time_of_day_risk() * 10,
        "total_score": score,
    }
