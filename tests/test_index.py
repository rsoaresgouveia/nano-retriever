from nano_retriever.index import Index


def _sample() -> Index:
    idx = Index()
    idx.add("d1", "the quick brown fox")
    idx.add("d2", "a lazy dog sleeps")
    idx.add("d3", "the fox and the hound")
    return idx


def test_search_ranks_relevant_first():
    results = _sample().search("fox")
    assert results
    assert results[0].document.id in {"d1", "d3"}


def test_len_reflects_documents():
    assert len(_sample()) == 3


def test_empty_index_returns_no_results():
    assert Index().search("anything") == []


def test_unknown_query_terms_do_not_crash():
    # Regression: an all-unknown query used to divide by zero in cosine().
    assert _sample().search("zzz qqq unknownword") == []
