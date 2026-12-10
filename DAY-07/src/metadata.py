
import hashlib
from pathlib import Path

def create_document_id(text: str) -> str:
    """
    Create a deterministic ID from document text.
    """
    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()

def create_metadata(
    file_path: str,
    text: str
) -> dict:
    path = Path(file_path)

    return {
        "document_id": create_document_id(text),
        "source": path.name,
        "file_type": path.suffix.lower(),
        "file_size_bytes": path.stat().st_size,
        "department": "HR",
        "document_type": "policy",
        "language": "en"
    }