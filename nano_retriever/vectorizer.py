"""TF-IDF vectorization built on the tokenizer."""
import math
from collections import Counter

from .tokenizer import tokenize


class TfidfVectorizer:
    """A minimal TF-IDF vectorizer producing sparse term -> weight maps."""

    def __init__(self) -> None:
        self.idf: dict[str, float] = {}
        self.vocabulary: list[str] = []

    def fit(self, documents: list[str]) -> "TfidfVectorizer":
        n = len(documents)
        document_frequency: "Counter[str]" = Counter()
        for doc in documents:
            for term in set(tokenize(doc)):
                document_frequency[term] += 1
        # Smoothed IDF so terms in every / no document stay well-defined.
        self.idf = {
            term: math.log((1 + n) / (1 + df)) + 1.0
            for term, df in document_frequency.items()
        }
        self.vocabulary = sorted(self.idf)
        return self

    def transform(self, text: str) -> dict[str, float]:
        counts = Counter(tokenize(text))
        total = sum(counts.values())
        if total == 0:
            return {}
        return {
            term: (count / total) * self.idf[term]
            for term, count in counts.items()
            if term in self.idf
        }

    def fit_transform(self, documents: list[str]) -> list[dict[str, float]]:
        self.fit(documents)
        return [self.transform(doc) for doc in documents]
