"""Text tokenization utilities."""
import re

_TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    """Lower-case a string and split it into alphanumeric tokens."""
    return _TOKEN_RE.findall(text.lower())
