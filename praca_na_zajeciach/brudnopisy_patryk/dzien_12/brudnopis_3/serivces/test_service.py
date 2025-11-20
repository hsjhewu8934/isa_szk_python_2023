def test_service(sample_user, test_data):
    assert sample_user["role"] == "admin"
