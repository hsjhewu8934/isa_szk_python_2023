print("-------------------- day 11 test--------")

import weather

from unittest.mock import patch

@patch("weather.get_wheather_from_api()")
def test_w(mock_fetch):
    mock_fetch.return_value = {"result":"sunny"}

    assert should_take_umbrella("asfas")

test_w()    
