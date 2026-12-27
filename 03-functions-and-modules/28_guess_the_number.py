import random

def play_game():
    number = random.randint(1, 10)
    trys = 0

    while True:
        user_number = int(input("Введіть ваше число: "))
        trys += 1
        if user_number > number:
            print("Число", user_number, "більше за загадане!")
        elif user_number < number:
            print("Число", user_number, "меньше за загадане!")
        else:
            print("Ви відгадали загадане число:", number)
            print("Кількість спроб:", trys)
            break
play_game()
