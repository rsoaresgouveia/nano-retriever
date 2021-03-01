"""Command-line interface for nano-retriever."""
import argparse
import sys
from pathlib import Path

from .index import Index


def build_index_from_dir(directory: str) -> Index:
    """Build an index from every .txt file in a directory (stem = document id)."""
    index = Index()
    for path in sorted(Path(directory).glob("*.txt")):
        index.add(path.stem, path.read_text(encoding="utf-8"))
    return index


def main(argv: "list[str] | None" = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nano-retriever",
        description="Tiny TF-IDF text search over a folder of .txt files.",
    )
    parser.add_argument("query", help="The search query")
    parser.add_argument("--docs", required=True, help="Directory of .txt documents")
    parser.add_argument("-k", "--top-k", type=int, default=5, help="Number of results")
    args = parser.parse_args(argv)

    index = build_index_from_dir(args.docs)
    results = index.search(args.query, top_k=args.top_k)
    if not results:
        print("No matches.")
        return 1
    for result in results:
        print(f"{result.score:.4f}\t{result.document.id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
