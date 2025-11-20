import pytest
import logging
import os

@pytest.fixture(params=["Alicja", "Bartek", "Celina"])
def user(request):
    return request.param


def test_user_has_name(user):
    assert isinstance(user, str)


def test_tmp_path(tmp_path):
    new_directory = tmp_path / "subdir"
    new_directory.mkdir()
    assert str(new_directory) == "asdsaa"


@pytest.mark.slow
def test_tmp_path(mocker):
    mock_obj = mocker.Mock()
