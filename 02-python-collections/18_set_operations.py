pc_games = {"GTA", "Minecraft", "CS2", "Rust"}
console_games = {"GTA", "FIFA", "Minecraft", "Spider-Man"}

print(pc_games.union(console_games))
print(pc_games.intersection(console_games))
print(pc_games.difference(console_games))

games = pc_games.union(console_games)
print("Кількість ігор:", len(games))
