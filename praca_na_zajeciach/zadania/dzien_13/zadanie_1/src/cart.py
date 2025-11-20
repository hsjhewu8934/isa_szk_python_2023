def calculate_total(prices, discount=0):
    if not prices:
        return 0
    
    for price in prices:
        if price < 0:
            raise ValueError("Cena nie moze byc ujemna")
    
    total = sum(prices)

    if discount:
        total = total * (1 - discount / 100)
    
    return round(total, 2)
