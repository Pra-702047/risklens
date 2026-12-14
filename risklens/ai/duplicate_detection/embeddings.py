"""Text embedding generation for similarity comparison."""
def get_embedding(text: str):
    # TODO: call an embedding API; placeholder returns a naive bag-of-words vector for dev
    if not text:
        return []
    return sorted(set(text.lower().split()))
