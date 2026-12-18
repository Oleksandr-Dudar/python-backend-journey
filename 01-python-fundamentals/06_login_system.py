# Exercise 06: Beginner login example with two roles
#
# Educational exercise only.
# Do not use hard-coded passwords like this in a real application.

login = input("Login: ")
password = input("Password: ")

admin_login = "admin"
admin_password = "1234"

user_login = "user"
user_password = "password"

if (
    (login == admin_login and password == admin_password)
    or (login == user_login and password == user_password)
):
    if login == admin_login:
        print("Welcome, administrator!")
    else:
        print("Welcome, user!")
else:
    print("Incorrect login or password")
