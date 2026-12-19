# BLOCK 1 — GAMES

games = [
    "Minecraft",
    "GTA V",
    "CS2",
    "Minecraft",
    "Rust"
]

games.append("Cyberpunk 2077")
games.remove("Minecraft")
print("Загальна кількість ігор:", len(games))
for game in games:
    print(game)

# BLOCK 2 — STUDIO ACCOUNT

account = {
    "username": "Legend",
    "plan": "Premium",
    "balance": 250,
    "is_active": True
}

print("Username:", account["username"])
print("Plan:", account["plan"])

account["plan"] = "Business"
account["email"] = "legend@gmail.com"

del account["balance"]

if "is_active" in account:
    print("Account active:", account["is_active"])

print("Кількість полів:", len(account))
for key, value in account.items():
    print(key, ":", value)

# BLOCK 3 — SUPPORTED PLATFORMS

platforms = (
    "Windows",
    "Linux",
    "macOS"
)

print("Платформи:", platforms[0], platforms[-1])

if "Windows" in platforms:
    print("Windows підтримується!")

for plat in platforms:
    print(plat)

# BLOCK 4 — GAME TAGS

tags = {
    "survival",
    "multiplayer",
    "sandbox",
    "survival",
    "shooter",
    "multiplayer"
}

tags.add("RPG")
tags.remove("shooter")

if "sandbox" in tags:
    print("Тег sandbox є в списку")
else:
    print("Тега sandbox немає в списку")

print("Кількість усіх тегів:", len(tags))
for tag in tags:
    print(tag)
