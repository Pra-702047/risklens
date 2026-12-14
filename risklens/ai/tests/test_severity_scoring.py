from severity_scoring.scorer import compute_severity


def test_emergency_keyword_pushes_toward_high_severity():
    complaint = {"description": "major accident, person unconscious", "evidence": ["photo1"]}
    score, tier = compute_severity(complaint, "accident", 0.9)
    assert tier in ("P0", "P1")


def test_low_signal_complaint_is_low_priority():
    complaint = {"description": "streetlight flickers sometimes", "evidence": []}
    score, tier = compute_severity(complaint, "streetlight", 0.6)
    assert tier in ("P2", "P3")
