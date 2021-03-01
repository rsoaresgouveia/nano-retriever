# Architecture

nano-retriever is a small, linear pipeline:

1. **tokenizer** — turns raw text into normalized tokens.
2. **vectorizer** — turns tokens into TF-IDF weight vectors.
3. **index** — stores documents and ranks them against a query by cosine similarity.
4. **cli** — a thin command-line wrapper over `index`.

Development follows GitFlow: `feature/*` -> `develop` -> `RC-<version>` -> `main`.
