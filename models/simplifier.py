# models/simplifier.py

from typing import List, Union
from transformers import pipeline, Pipeline


class PrivacyPolicySimplifier:
    """
    Use a summarization model (BART) to shorten and simplify
    long, complex privacy policies into clearer text.
    """

    def __init__(
        self,
        model_name: str = "facebook/bart-large-cnn",
        device: int = -1,      # -1 = CPU, 0 = first GPU
        max_length: int = 160, # summary length per chunk
        min_length: int = 60,
        num_beams: int = 4,
    ) -> None:
        self.model_name = model_name
        self.max_length = max_length
        self.min_length = min_length
        self.num_beams = num_beams

        self._pipe: Pipeline = pipeline(
            "summarization",
            model=self.model_name,
            device=device,
        )

    def simplify_one(self, text: str) -> str:
        """
        Summarise a single chunk of text.
        """
        if not text or not text.strip():
            return ""

        result = self._pipe(
            text,
            max_length=self.max_length,
            min_length=self.min_length,
            num_beams=self.num_beams,
            do_sample=False,
            no_repeat_ngram_size=3,  # reduce copy-paste style repetition
        )

        return result[0]["summary_text"].strip()

    def simplify_batch(self, texts: List[str]) -> List[str]:
        """
        Summarise a list of chunks.
        """
        cleaned = [t for t in texts if t and t.strip()]
        if not cleaned:
            return []

        results = self._pipe(
            cleaned,
            max_length=self.max_length,
            min_length=self.min_length,
            num_beams=self.num_beams,
            do_sample=False,
            no_repeat_ngram_size=3,
        )

        simplified = [r["summary_text"].strip() for r in results]
        return simplified

    def __call__(self, text: Union[str, List[str]]) -> Union[str, List[str]]:
        if isinstance(text, str):
            return self.simplify_one(text)
        return self.simplify_batch(text)
