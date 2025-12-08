# src/postprocessing.py

from typing import List


def merge_chunks(chunks: List[str]) -> str:
    """
    Merge simplified chunks into a single readable text.
    """
    cleaned = [c.strip() for c in chunks if c and c.strip()]
    return "\n\n".join(cleaned)


def convert_to_bullets(text: str) -> str:
    """
    Convert plain text into bullet points if bullets are missing.
    Very simple rule-based handling.
    """
    if not text or not text.strip():
        return ""

    # If it already looks like bullet points, just return as is
    if "- " in text or "• " in text:
        return text

    # Otherwise, split on sentence boundaries and make bullets
    parts = text.replace("\n", " ").split(".")
    bullets = []
    for part in parts:
        line = part.strip()
        if line:
            bullets.append(f"- {line}.")

    return "\n".join(bullets)
