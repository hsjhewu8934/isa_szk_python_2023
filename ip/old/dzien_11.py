import unittest

class Shop:
    def __init__(self):
        self.orders = 0
    def add_order(self):
        self.orders += 1
    def reset(self):
        self.orders = 0


class TestCounter(unittest.TestCase):
    def setUp(self):
        self.counter = 0
        print("Przygotowanie testu")
        self.shop = Shop()
    def tearDown(self):
        print("Sprzątanie po teście")
        self.shop.reset()
    def test_increment(self):
        self.counter += 1
        self.assertEqual(self.shop.orders, 0)
    def test_Add_sigle_order(self):
        old_order=self.shop.orders
        self.shop.add_order()
        self.assertEqual(self.shop.orders,old_order + 1)


    def test_reset(self):
        self.counter = 0
        self.assertEqual(self.counter, 0)




if __name__ == "__main__":
    unittest.main(verbosity=2)
