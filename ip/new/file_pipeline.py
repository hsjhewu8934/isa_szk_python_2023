from file_tools import read_file, clean_text_block, stats_for_text


def analyze_file(path: str) -> dict:
    raw = read_file(path)
    cleaned = clean_text_block(raw)
    stats = stats_for_text(cleaned)
    return {
        "path": path,
        "raw": raw,
        "cleaned": cleaned,
        "stats": stats,
    }
