# src/preprocessing.py

import re
from typing import List


def clean_text(text: str) -> str:
    """
    Basic cleaning for privacy policy text:
    - remove extra whitespace
    - remove multiple newlines
    - normalize spaces
    """
    if not text:
        return ""

    # Remove leading/trailing spaces
    text = text.strip()

    # Replace multiple newlines with a single newline
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    # Replace multiple spaces/tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    return text


def split_into_chunks(
    text: str,
    max_words: int = 300,
    overlap_words: int = 50,
) -> List[str]:
    """
    Split long text into overlapping chunks so they fit model limits.
    Approximate by word count.

    Example:
    - max_words = 300
    - overlap_words = 50
    """
    text = clean_text(text)
    if not text:
        return []

    words = text.split()
    n = len(words)
    chunks: List[str] = []

    start = 0
    while start < n:
        end = min(start + max_words, n)
        chunk_words = words[start:end]
        chunk = " ".join(chunk_words).strip()
        if chunk:
            chunks.append(chunk)
        # move start with overlap
        if end == n:
            break
        start = end - overlap_words

    return chunks
