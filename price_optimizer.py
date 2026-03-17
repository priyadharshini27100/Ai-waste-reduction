def get_discount(price, leftover):

    if leftover > 30:
        discount = 0.30
    elif leftover > 20:
        discount = 0.20
    elif leftover > 10:
        discount = 0.10
    else:
        discount = 0

    new_price = price * (1 - discount)

    return new_price, discount