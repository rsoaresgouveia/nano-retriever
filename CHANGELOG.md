# Changelog

All notable changes to this project are documented here.

## [0.2.0] - 2021-11-12
### Added
- Command-line interface (`nano-retriever`) to search a folder of `.txt` files.
- Stopword removal in the tokenizer (enabled by default).
### Changed
- Faster cosine similarity by iterating the smaller vector.
### Fixed
- Guard cosine similarity against empty vectors — an all-unknown query no longer
  crashes with a division-by-zero.

## [0.1.0] - 2021-04-11
### Added
- Tokenizer with lowercasing and alphanumeric splitting.
- TF-IDF vectorizer with smoothed IDF.
- In-memory index with cosine-similarity search.
