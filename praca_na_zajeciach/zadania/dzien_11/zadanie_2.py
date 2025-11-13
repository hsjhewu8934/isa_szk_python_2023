import unittest

from unittest.mock import patch

from copy_weather import should_take_umbrella

class TestWeather(unittest.TestCase):

    def test_should_not_take_imbrella_when_sunny(self):
        with patch("copy_weather.get_weather_from_api") as mock_weatcher:
            mock_weatcher.return_value = "sunny"

            result = should_take_umbrella("Gdańsk")

            self.assertFalse(result)

    def test_should_take_umbrella_when_rainy(self):
        with patch("copy_weather.get_weather_from_api") as mock_weatcher:
            mock_weatcher.return_value = "rainy"

            result = should_take_umbrella("Gdańsk")

            self.assertTrue(result)

if __name__ == "__main__":
    unittest.main()
