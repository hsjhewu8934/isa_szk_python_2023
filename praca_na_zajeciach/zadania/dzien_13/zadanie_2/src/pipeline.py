from src.text_utils import word_count, top_n_words


def process_text(text):
    counts = word_count(text)
    return top_n_words(counts, 3)
