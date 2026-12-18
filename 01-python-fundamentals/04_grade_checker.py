# Exercise 04: Grade checker

score = int(input("Enter your score (0-100): "))

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print("Excellent")
elif score >= 75:
    print("Good")
elif score >= 60:
    print("Satisfactory")
else:
    print("Not passed")
