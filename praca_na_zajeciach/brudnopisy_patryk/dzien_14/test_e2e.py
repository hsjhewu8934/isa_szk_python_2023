import pytest
from pipeline import analyze_text


@pytest.mark.parametrize(
    "text, cleaned_text, expected_counts",
    (
        ("Ala ma kota, Ala ma psa.", "ala ma kota ala ma psa", ("ala", 2)),
        ("M,arek ma geKona", "marek ma gekona", ("marek", 1)),        
    )
)
def test_analyze_text_e2e(text, cleaned_text, expected_counts):
    result = analyze_text(text)

    assert result["original"] == text
    assert result["cleaned"] == cleaned_text
    key, count = expected_counts
    assert result["counts"][key] == count
