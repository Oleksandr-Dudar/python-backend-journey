secret_number = 7
user_number = int(input("Введіть ваше число: "))
attempts = 1

while user_number != secret_number:
    if user_number < secret_number:
        print("Загадане число більше!")
    else:
        print("Загадане число менше!")

    user_number = int(input("Спробуйте ще раз: "))
    attempts += 1

print("Вітаємо, ви вгадали! Кількість спроб:", attempts)
