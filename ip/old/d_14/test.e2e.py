# tests/test_e2e.py
from pipeline import analyze_text

def test_analyze_text_e2e():
    text = "Ala ma kota, Ala ma psa."
    result = analyze_text(text)
    assert result["original"] == text
    assert result["cleaned"] == "ala ma kota ala ma psa"
    assert result["counts"]["ala"] == 2

