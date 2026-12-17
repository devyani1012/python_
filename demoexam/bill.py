
def calculate_bill(products):
    total = 0

    for p in products:
        total += p.price * p.quantity

    return total
