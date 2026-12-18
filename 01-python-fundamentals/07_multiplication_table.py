# Exercise 07: Multiplication table using a while loop

number = int(input("Enter a number: "))
multiplier = 1

while multiplier <= 10:
    result = number * multiplier
    print(number, "x", multiplier, "=", result)
    multiplier += 1
