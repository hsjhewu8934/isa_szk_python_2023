def calculate_price(price, quantity, discount_percent=0):
    total = price * quantity
    if discount_percent > 0:
        discount_amount = total * (discount_percent / 100)
        total -= discount_amount
    
    return total


print(calculate_price(100, 3))
print(calculate_price(50, 4, discount_percent=10))
