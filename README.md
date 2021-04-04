# nano-retriever

> A tiny, dependency-free text retrieval library (TF-IDF + cosine similarity).

nano-retriever turns a handful of text documents into TF-IDF vectors and ranks
them against a query using cosine similarity — a few hundred lines of pure Python
standard library, no numpy, no external dependencies.

## Why

A compact, readable reference implementation of classic information retrieval:
tokenization, TF-IDF weighting, and cosine ranking. Handy for learning, for small
search-over-notes tools, or as the retrieval half of a minimal RAG pipeline.

## Install

```bash
pip install -e .
```

## Quick start

```python
from nano_retriever import Index

index = Index()
index.add("d1", "the quick brown fox")
index.add("d2", "a lazy dog sleeps in the sun")
index.add("d3", "the fox and the hound")

for result in index.search("fox", top_k=2):
    print(result.document.id, round(result.score, 3))
```

## Testing

```bash
pytest -q
```

## License

MIT — see [LICENSE](LICENSE).
