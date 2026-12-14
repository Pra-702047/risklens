"""
Object storage upload/signed URLs, backed by Firebase Storage
(replaces the old generic S3-compatible storage_service).
"""
import uuid
from app.core.database import bucket


def upload_evidence(file_bytes: bytes, content_type: str, complaint_id: str) -> str:
    """Uploads evidence to Firebase Storage under evidence/{complaint_id}/{uuid}, returns public URL."""
    file_id = str(uuid.uuid4())
    ext = content_type.split("/")[-1]
    blob_path = f"evidence/{complaint_id}/{file_id}.{ext}"
    blob = bucket.blob(blob_path)
    blob.upload_from_string(file_bytes, content_type=content_type)
    blob.make_public()   # MVP simplicity; use signed URLs with expiry for production
    return blob.public_url


def generate_signed_url(blob_path: str, expiry_minutes: int = 60) -> str:
    blob = bucket.blob(blob_path)
    return blob.generate_signed_url(expiration=expiry_minutes * 60)
