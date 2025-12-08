# src/pipeline.py

from typing import Optional

from models.simplifier import PrivacyPolicySimplifier
from src.preprocessing import split_into_chunks, clean_text
from src.postprocessing import merge_chunks, convert_to_bullets



# Initialize one global simplifier (so Streamlit doesn't reload it every time)
_simplifier: Optional[PrivacyPolicySimplifier] = None


def get_simplifier() -> PrivacyPolicySimplifier:
    global _simplifier
    if _simplifier is None:
        _simplifier = PrivacyPolicySimplifier()
    return _simplifier


def simplify_policy(
    text: str,
    chunk_max_words: int = 300,
    chunk_overlap_words: int = 50,
) -> str:
    """
    End-to-end pipeline:
    1. Clean raw text
    2. Split into chunks
    3. Simplify each chunk using HF model
    4. Merge chunks back
    """
    text = clean_text(text)
    if not text:
        return ""

    chunks = split_into_chunks(
        text,
        max_words=chunk_max_words,
        overlap_words=chunk_overlap_words,
    )

    simplifier = get_simplifier()
    simplified_chunks = simplifier.simplify_batch(chunks)
    merged = merge_chunks(simplified_chunks)

    # Ensure bullet formatting
    final_output = convert_to_bullets(merged)

    return final_output.strip()

