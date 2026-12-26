"""Text helpers for consistent API output."""
def normalize_name(name: str) -> str:
    return " ".join(name.strip().split())
