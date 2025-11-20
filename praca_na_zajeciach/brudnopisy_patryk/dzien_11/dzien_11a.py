import unittest
from unittest import TestCase


class TestMath(TestCase):
    def test_add(self):
        result = 2 + 2

        self.assertEqual(result, 4)

    def test_add2(self):
        result = 2 + 4
        self.assertEqual(result, 4)


    def test_is_none(self):
        result = None
        self.assertIsNone(result)



class TestCounter(TestCase):
    def setUp(self):
        self.counter = 0
        print("Przygotowanie testu")
    
    def tearDown(self):
        print("Sprzatanie po tescie")
    
    def test_increment(self):
        self.counter += 1
        self.assertEqual(self.counter, 1)

    def test_reset(self):
        self.counter = 0
        self.assertEqual(self.counter, 0)


if __name__ == "__main__":
    unittest.main()
