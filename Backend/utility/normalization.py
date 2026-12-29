import re
import unicodedata


def normalize_name(name: str) -> str:
    """Normalize a counter party name for consistent matching and storage."""
    normalized = unicodedata.normalize("NFKC", name).strip().lower()
    cleaned = re.sub(r"[^a-z0-9\s]", " ", normalized)
    collapsed = re.sub(r"\s+", " ", cleaned).strip()
    return (collapsed or normalized)[:225]
