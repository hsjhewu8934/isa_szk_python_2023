def clean_text(text):
    return text.lower().replace(",", "").replace(".", "")


def count_words(text):
    words = text.split()
    return {w: words.count(w) for w in set(words)}
