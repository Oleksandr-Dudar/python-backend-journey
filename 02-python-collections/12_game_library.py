games = ["GTA", "PUBG", "ROBLOX", "MINECRAFT", "CS2"]

games[1] = "RUST"
games.append("DAYZ")
games.remove("CS2")

print("Кількість ігор в бібліотеці:", len(games))
print("Список доступних ігор")

for game in games:
    print(game)

user = input("Введіть назву гри: ")

if user in games:
    print("Гру", user, "знайдено в бібліотеці")
else:
    print("На жаль, гру", user, "не знайдено в бібліотеці")
