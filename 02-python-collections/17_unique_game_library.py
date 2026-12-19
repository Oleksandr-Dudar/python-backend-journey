games = {"GTA", "Minecraft", "Roblox", "GTA", "CS2", "Minecraft"}

print(games)
print("Кількість ігор:", len(games))

games.add("Cyberpunk")
games.remove("Roblox")

user_game = input("Яку гру ви шукаєте?: ")

if user_game in games:
    print("Гру", user_game, "знайдено!")
else:
    print("Гру", user_game, "не знайдено!")

for game in games:
    print(game)
