account = {
    "username": "Legend",
    "plan": "Premium",
    "email": "legend@gmail.com",
    "max_devices": 5,
}

print("Username:", account["username"])
print("Plan:", account["plan"])

account["plan"] = "Business"
account["is_active"] = True
del account["max_devices"]

if "email" in account:
    print("Email знайдено!")

for key, value in account.items():
    print(key, ":", value)

print("Кількість полів:", len(account))
