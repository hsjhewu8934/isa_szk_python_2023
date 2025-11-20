def calculate_total(prices,discount = 0):
    wynik = sum(prices) *(1 - discount / 100)
#    if prices == None:
#        wynik = 0
    if not prices:
        wynik = 0
    
    for price in prices:
        if price <0:
            raise ValueError("asdaswq")
    if wynik <0:
        raise ValueError("asdsad")

    return wynik

#gf = [2,3,5]

#print(calculate_total(gf,10))

