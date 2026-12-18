# Exercise 05: Age-based access check

age = int(input("How old are you? "))

if age < 0 or age > 120:
    print("Invalid age")
elif age < 18:
    print("Access denied")
else:
    print("Access granted")
