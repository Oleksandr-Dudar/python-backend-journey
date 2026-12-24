def add_bonus(balance, bonus):
    result = balance + bonus
    return result


def buy_item(balance, price):
    result = balance - price
    return result


balance = 500
balance = add_bonus(balance, 100)
balance = buy_item(balance, 250)
print("Balance:", balance)
