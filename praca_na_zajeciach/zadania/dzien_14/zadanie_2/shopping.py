class ShoppingCard:

    def __init__(self):
        self._products = []

    def add_product(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self._products.append({"name": name, "price": float(price)})

    def remove_product(self, name):
        to_delete = []
        for ind, product in enumerate(self._products):
            if product["name"] == name:
                to_delete.append(ind)
        for ind in to_delete:
            del self._products[ind]

    def count(self):
        return len(self._products)

    def total(self):
        return sum(p["price"] for p in self._products)

    def average_price(self):
        if not self._products:
            return 0
        return self.total() / self.count()

    def to_dict(self):
        return {
            "products": self._products,
            "total": self.total(),
            "count": self.count(),
            "average_price": self.average_price()
        }
