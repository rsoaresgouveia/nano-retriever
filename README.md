# nano-retriever

> A tiny, dependency-free text retrieval library and CLI (TF-IDF + cosine similarity).

[![CI](https://github.com/rsoaresgouveia/nano-retriever/actions/workflows/ci.yml/badge.svg)](https://github.com/rsoaresgouveia/nano-retriever/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.10+-3776AB)

nano-retriever turns a handful of text documents into TF-IDF vectors and ranks
them against a query using cosine similarity — a few hundred lines of pure Python
standard library, no numpy, no external dependencies.

## Features

- **Tokenizer** — lowercasing, alphanumeric splitting, optional stopword removal.
- **TF-IDF vectorizer** — smoothed IDF, sparse term -> weight vectors.
- **In-memory index** — add documents, search by cosine similarity, top-k ranking.
- **CLI** — search a folder of `.txt` files from the terminal.
- **Zero dependencies** — Python standard library only.

## Install

```bash
pip install -e .
```

## Library usage

```python
from nano_retriever import Index

index = Index()
index.add("d1", "the quick brown fox")
index.add("d2", "a lazy dog sleeps in the sun")
index.add("d3", "the fox and the hound")

for result in index.search("fox", top_k=2):
    print(result.document.id, round(result.score, 3))
```

## CLI usage

```bash
nano-retriever "quick fox" --docs ./corpus -k 3
```

Given a folder of `.txt` files, it prints the best matches as `score<TAB>doc-id`.

## API

| Symbol | Description |
|--------|-------------|
| `Index.add(doc_id, text)` | Add a document to the index. |
| `Index.search(query, top_k=5)` | Return ranked `SearchResult`s with score > 0. |
| `tokenize(text, remove_stopwords=True)` | Tokenize a string. |
| `TfidfVectorizer` | Fit / transform documents into TF-IDF vectors. |

## Testing

Tests must pass before every commit — see [CONTRIBUTING.md](CONTRIBUTING.md).

```bash
pytest -q
```

## License

MIT — see [LICENSE](LICENSE).
