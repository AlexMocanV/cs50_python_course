from project import is_valid_word, load_words, remaining_candidates


def test_is_valid_word():
    assert is_valid_word("crane", ["CRANE", "SLATE"])
    assert is_valid_word("SLATE", ["CRANE", "SLATE"])
    assert not is_valid_word("zzzzz", ["CRANE", "SLATE"])


def test_load_words():
    words = load_words("valid_solutions.csv")
    # The first word in the file must be included too (it is not a header)
    assert words[0] == "ABACK"
    assert "HORSE" in words
    assert all(len(w) == 5 for w in words)


def test_remaining_candidates():
    assert remaining_candidates(["cat", "dog", "bird"], "o") == 2
    assert remaining_candidates(["cat", "dog", "bird"], "") == 3
    assert remaining_candidates(["cat", "dog", "bird"], "xyz") == 3