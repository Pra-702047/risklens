"""AI service config -- model/API keys, thresholds. Mirrors backend/app/core/config.py values."""
import os

LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_MODEL = os.getenv("LLM_MODEL", "")
CONFIDENCE_HIGH_THRESHOLD = float(os.getenv("AI_CONFIDENCE_HIGH_THRESHOLD", 0.85))
CONFIDENCE_LOW_THRESHOLD = float(os.getenv("AI_CONFIDENCE_LOW_THRESHOLD", 0.50))
DUPLICATE_GEO_RADIUS_METERS = 150
DUPLICATE_TIME_WINDOW_MINUTES = 60
