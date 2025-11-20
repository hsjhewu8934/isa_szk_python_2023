from src.pipeline import process_text


def test_process_text_integration():
    text = "ala ma kota ala kot ma"

    result = process_text(text)

    assert result == [
        ("ala", 2),
        ("ma", 2),
        ("kot", 1),
    ]
