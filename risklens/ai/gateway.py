"""
Single entrypoint: process(complaint) -> structured classification + severity result.
Bundles text/image/audio into one call to classification/, then scores severity.
"""
from classification.text_classifier import classify_text
from classification.image_classifier import classify_image
from severity_scoring.scorer import compute_severity
from severity_scoring.explainability import explain_severity


def process(complaint: dict) -> dict:
    text_result = classify_text(complaint.get("description", ""))
    # image_result = classify_image(complaint.get("primary_evidence_url"))  # wired once evidence upload flow is live

    category = text_result["category"]
    confidence = text_result["confidence"]

    severity_score, severity_tier = compute_severity(complaint, category, confidence)
    breakdown = explain_severity(complaint, category, confidence, severity_score)

    return {
        "category": category,
        "subcategory": text_result.get("subcategory"),
        "confidence": confidence,
        "severity": severity_tier,
        "severity_score": severity_score,
        "severity_breakdown": breakdown,
    }
