from text_utils import clean_text, count_words
    def analyze_text(text):
        cleaned = clean_text(text)
        counts = count_words(cleaned)
        return {
            "original": text,
            "cleaned": cleaned,
            "counts": counts,
        }
