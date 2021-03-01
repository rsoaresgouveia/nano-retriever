from nano_retriever.vectorizer import TfidfVectorizer


def test_fit_transform_shapes():
    docs = ["the cat sat", "the dog ran"]
    vectors = TfidfVectorizer().fit_transform(docs)
    assert len(vectors) == 2
    assert all(isinstance(v, dict) for v in vectors)


def test_common_terms_have_lower_weight():
    docs = ["apple banana", "apple cherry", "apple date"]
    vec = TfidfVectorizer().fit(docs)
    # "apple" appears in every document, so its idf is the smallest.
    assert vec.idf["apple"] < vec.idf["banana"]


def test_empty_text_yields_empty_vector():
    vec = TfidfVectorizer().fit(["hello world"])
    assert vec.transform("") == {}
