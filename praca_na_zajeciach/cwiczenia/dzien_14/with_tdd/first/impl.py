
class Order:
    def __init__(self, order_id, value):
        self.value = value
        self.order_id = order_id


class OrderStatsCalculator:
    def __init__(self, orders):
        self.orders = orders

    def total_orders(self):
        return len(self._orders)
