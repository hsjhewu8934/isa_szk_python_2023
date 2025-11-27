def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def clean_text_block(text: str) -> str:
    cleaned_lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue  # pomijamy puste linie
        if stripped.startswith("#"):
            continue  # pomijamy komentarze
        cleaned_lines.append(stripped)
    return "\n".join(cleaned_lines)


def stats_for_text(text: str) -> dict:
    lines = text.splitlines()
    num_lines = len(lines)
    num_chars = len(text)
    num_words = sum(len(line.split()) for line in lines)
    return {
        "lines": num_lines,
        "words": num_words,
        "chars": num_chars,
    }
