from text_utils import clean_text, count_words
import pytest

@pytest.mark.integration
def test_clean_and_count_integration():
    text = "Hello, hello world"
    cleaned = clean_text(text)
    counts = count_words(cleaned)

    assert counts == {"hello": 2, "world": 1}

