"""
V2 feature -- AI before/after image comparison to flag obvious non-matches
(wrong location, no visible change) for human review. Never auto-closes
a ticket without at least a spot-check path.
"""
def compare_before_after(before_url: str, after_url: str) -> dict:
    # TODO: vision LLM comparison call; placeholder always defers to human review
    return {"match_confidence": 0.0, "requires_human_review": True}
