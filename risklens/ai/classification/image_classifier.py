"""
Vision-LLM scene understanding for uploaded photos -- detects potholes,
illegal parking, accidents, road damage, etc. Placeholder for MVP;
wire to a vision-capable LLM API call once evidence upload is live.
"""
def classify_image(image_url: str) -> dict:
    # TODO: call vision LLM API with image_url, parse structured detection result
    return {"detected_objects": [], "confidence": 0.0}
