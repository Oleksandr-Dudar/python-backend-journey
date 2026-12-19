games = ["GTA", "Minecraft", "Rust", "CS2", "Roblox"]

print(games[0], games[-1])

games.append("PUBG")
games.remove("Roblox")

print(len(games))

for game in games:
    print(game)
