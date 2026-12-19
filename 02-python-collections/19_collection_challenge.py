games = [
    "GTA V",
    "Minecraft",
    "CS2",
    "Rust",
    "GTA V",
]

my_games = {
    "GTA V",
    "Minecraft",
    "CS2",
    "Rust",
}

friend_games = {
    "GTA V",
    "Minecraft",
    "Dota 2",
    "Fortnite",
}

username = "Legend"
plan = "Premium"
max_devices = 5

account = [username, plan, max_devices]

games.append("Cyberpunk 2077")
games.remove("GTA V")

print("Кількість ігор:", len(games))
print("Бібліотека ігор:")
for game in games:
    print(game)

print("\nНалаштування акаунта:")
for setting in account:
    print(setting)

print("Кількість налаштувань:", len(account))

if "Premium" in account:
    print("Premium акаунт активний!")
else:
    print("Premium акаунт неактивований!")

print("\nОднакові ігри:", my_games.intersection(friend_games))
print("Усі унікальні ігри:", my_games.union(friend_games))
print("Ігри, які є тільки в мене:", my_games.difference(friend_games))
