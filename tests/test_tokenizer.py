from nano_retriever.tokenizer import tokenize


def test_lowercases_and_splits():
    assert tokenize("Hello, WORLD!") == ["hello", "world"]


def test_numbers_are_kept():
    assert tokenize("abc 123 def") == ["abc", "123", "def"]


def test_empty_string_yields_no_tokens():
    assert tokenize("") == []


def test_stopwords_removed_by_default():
    assert tokenize("the cat is on the mat") == ["cat", "mat"]


def test_stopwords_kept_when_disabled():
    result = tokenize("the cat is on the mat", remove_stopwords=False)
    assert "the" in result and "on" in result
