def price_after_discount(price, discount=10):
    price_after_discount=price - (price* discount/100)
    return price_after_discount 
print(price_after_discount(2000), price_after_discount(2000, 25)) 