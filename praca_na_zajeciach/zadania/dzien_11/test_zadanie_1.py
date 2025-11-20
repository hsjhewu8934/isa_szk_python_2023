from zadanie_1 import Shop

import unittest


class TestShop(unittest.TestCase):
    def setUp(self):
        self.shop = Shop()
    
    def tearDown(self):
        self.shop.reset()

    def test_initial_orders_count(self):
        self.assertEqual(self.shop.orders, 0)

    def test_add_single_order(self):
        old_order = self.shop.orders
        self.shop.add_order()
        self.assertEqual(self.shop.orders, old_order + 1)

    def test_reset_orders(self):
        self.shop.orders = 5

        self.shop.reset()

        self.assertEqual(self.shop.orders, 0)

