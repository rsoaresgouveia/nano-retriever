"""nano-retriever — a tiny, dependency-free text retrieval library."""
from .index import Document, Index, SearchResult
from .tokenizer import tokenize
from .vectorizer import TfidfVectorizer

__all__ = ["Document", "Index", "SearchResult", "tokenize", "TfidfVectorizer"]
__version__ = "0.2.0"
