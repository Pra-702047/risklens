"""
Thin client calling the ai/ package. Backend never talks to the LLM API
directly -- always through this boundary, keeping AI logic swappable
and keys out of module code.
"""
import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../../../ai"))

from gateway import process as ai_process   # ai/gateway.py
from duplicate_detection.clustering import find_match


def classify_and_score(complaint: dict) -> dict:
    return ai_process(complaint)


def find_duplicate_cluster(db, complaint: dict):
    return find_match(db, complaint)
