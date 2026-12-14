"""
LLM prompt-based category classifier.
Calls an LLM API (see prompts/classification_prompt.md) and parses a
structured JSON response -- category, subcategory, confidence.
"""
CATEGORIES = [
    "accident", "traffic_jam", "rash_driving", "illegal_parking",
    "road_damage", "waterlogging", "streetlight", "encroachment",
    "garbage", "water_leakage", "other",
]


def classify_text(description: str) -> dict:
    # TODO: replace with a real LLM API call using the prompt in
    # classification/prompts/classification_prompt.md
    if not description:
        return {"category": "other", "subcategory": None, "confidence": 0.3}

    # naive placeholder keyword match so the pipeline runs end-to-end in dev
    lowered = description.lower()
    for cat in CATEGORIES:
        if cat.replace("_", " ") in lowered:
            return {"category": cat, "subcategory": None, "confidence": 0.9}

    return {"category": "other", "subcategory": None, "confidence": 0.4}
