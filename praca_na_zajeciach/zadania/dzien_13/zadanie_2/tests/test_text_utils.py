import pytest

from src.text_utils import word_count, top_n_words


def test_word_count_basic():
    text = "ala ma kota ala"
    result = word_count(text)

    assert result == {"ala": 2, "ma": 1, "kota": 1}


def test_word_count_empty_string():
    text = ""
    result = word_count(text)

    assert result == {}


def test_word_count_multiple_spaces_and_newlines():
    text = "ala    ma\nkota   ala"
    result = word_count(text)

    assert result == {"ala": 2, "ma": 1, "kota": 1}


def test_top_n_words_basic_sorting_and_limit():
    counts = {"b": 2, "a": 2, "c": 1}

    result = top_n_words(counts, 2)

    assert result == [("a", 2), ("b", 2)]


def test_top_n_words_n_grater_than_number_of_words():
    counts = {"ala": 3, "ma": 1}
    result = top_n_words(counts, 10)

    assert result == [("ala", 3), ("ma", 1)]


def test_top_n_words_zero_negative_n():
    counts = {"ala": 3, "ma": 1}
    assert top_n_words(counts, 0) == []
    assert top_n_words(counts, -1) == []
    
