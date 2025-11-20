class Shop:
    def __init__(self):
        self.orders = 0
    
    def add_order(self):
        self.orders += 1
    
    def reset(self):
        self.orders = 0
