"""In-memory document index with cosine-similarity search."""
import math
from dataclasses import dataclass

from .vectorizer import TfidfVectorizer


@dataclass(frozen=True)
class Document:
    id: str
    text: str


@dataclass(frozen=True)
class SearchResult:
    document: Document
    score: float


def _cosine(a: dict[str, float], b: dict[str, float]) -> float:
    if not a or not b:
        return 0.0
    # Iterate the smaller vector for the dot product.
    if len(a) > len(b):
        a, b = b, a
    dot = sum(value * b.get(term, 0.0) for term, value in a.items())
    norm_a = math.sqrt(sum(v * v for v in a.values()))
    norm_b = math.sqrt(sum(v * v for v in b.values()))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


class Index:
    """Add documents, then search them by cosine similarity over TF-IDF vectors."""

    def __init__(self) -> None:
        self._documents: list[Document] = []
        self._vectorizer = TfidfVectorizer()
        self._vectors: list[dict[str, float]] = []
        self._dirty = False

    def add(self, doc_id: str, text: str) -> "Index":
        self._documents.append(Document(doc_id, text))
        self._dirty = True
        return self

    def _rebuild(self) -> None:
        self._vectors = self._vectorizer.fit_transform(
            [doc.text for doc in self._documents]
        )
        self._dirty = False

    def search(self, query: str, top_k: int = 5) -> list[SearchResult]:
        if not self._documents:
            return []
        if self._dirty:
            self._rebuild()
        query_vector = self._vectorizer.transform(query)
        scored = [
            SearchResult(doc, _cosine(query_vector, vec))
            for doc, vec in zip(self._documents, self._vectors)
        ]
        scored.sort(key=lambda r: r.score, reverse=True)
        return [r for r in scored[:top_k] if r.score > 0.0]

    def __len__(self) -> int:
        return len(self._documents)
