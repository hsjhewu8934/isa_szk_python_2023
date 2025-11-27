import pytest
from file_tools import read_file, clean_text_block, stats_for_text
from file_pipeline import analyze_file


@pytest.mark.integration
def test_read_clean_stats_integration(tmp_path):
    content = "# komentarz\nAla ma kota\n\nAla ma psa\n"
    path = tmp_path / "samble.txt"
    path.write_text(content)

    raw = read_file(str(path))
    cleaned = clean_text_block(raw)
    stats = stats_for_text(cleaned)

    for line in cleaned.splitlines():
        assert not line.strip().startswith("#")
        assert line.strip() != ""
    
    assert stats["lines"] == 2
    assert stats["words"] == 6


@pytest.mark.e2e
def test_analyze_file_e2e(tmp_path):
    content = """# pierszy komentarz\n
\n
Ala ma kota\n
# drugi komentarz\n
Ala ma psa\n
"""
    path = tmp_path / "input.txt"
    path.write_text(content)
    result = analyze_file(str(path))

    assert result["path"] == str(path)

    cleaned = result["cleaned"]
    for line in cleaned.splitlines():
        assert not line.strip().startswith("#")
        assert line.strip() != ""
    assert result["stats"]["lines"] == 2
    assert result["stats"]["words"] == 6
