"""Simple offset-based pagination helper for Firestore query results."""
def paginate(items: list, page: int = 1, page_size: int = 20) -> dict:
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "items": items[start:end],
        "total": len(items),
        "page": page,
        "page_size": page_size,
    }
