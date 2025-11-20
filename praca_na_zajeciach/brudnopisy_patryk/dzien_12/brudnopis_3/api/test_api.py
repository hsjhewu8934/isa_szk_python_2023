def test_api(sample_user, test_data):
    assert sample_user["role"] == "admin"
    assert "key1" in test_data
