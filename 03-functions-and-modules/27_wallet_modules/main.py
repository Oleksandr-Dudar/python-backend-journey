from wallet import add_bonus
from wallet import buy_item

user_balance = int(input("Введіть ваш баланс: "))

user_balance = add_bonus(user_balance, 100)
user_balance = buy_item(user_balance, 250)
print("Ваш баланс:", user_balance)
