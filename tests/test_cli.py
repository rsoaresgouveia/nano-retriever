from nano_retriever.cli import build_index_from_dir, main


def _make_docs(tmp_path):
    (tmp_path / "alpha.txt").write_text("the quick brown fox", encoding="utf-8")
    (tmp_path / "beta.txt").write_text("a lazy sleeping dog", encoding="utf-8")
    return tmp_path


def test_build_index_from_dir(tmp_path):
    index = build_index_from_dir(str(_make_docs(tmp_path)))
    assert len(index) == 2


def test_main_finds_match(tmp_path, capsys):
    code = main(["fox", "--docs", str(_make_docs(tmp_path))])
    out = capsys.readouterr().out
    assert code == 0
    assert "alpha" in out


def test_main_reports_no_match(tmp_path, capsys):
    code = main(["zzzznomatch", "--docs", str(_make_docs(tmp_path))])
    assert code == 1
    assert "No matches" in capsys.readouterr().out
