from nano_retriever.tokenizer import tokenize


def test_lowercases_and_splits():
    assert tokenize("Hello, WORLD!") == ["hello", "world"]


def test_numbers_are_kept():
    assert tokenize("abc 123 def") == ["abc", "123", "def"]


def test_empty_string_yields_no_tokens():
    assert tokenize("") == []
