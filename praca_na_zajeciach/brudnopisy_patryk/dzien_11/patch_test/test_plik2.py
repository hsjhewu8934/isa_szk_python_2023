import unittest
from plik2 import call_api_for_user
from unittest import TestCase
from unittest.mock import patch, Mock


class TestPlik2(TestCase):

    def test_call_api_for_user(self):
        with patch("plik2.fetch_data_from_api") as mock_fetch_data_from_api:
            call_api_for_user(Mock())

        mock_fetch_data_from_api.assert_called()



if __name__ == "__main__":
    unittest.main()
