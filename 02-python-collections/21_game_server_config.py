server = {
    "name": "Survival Server",
    "game": "Minecraft",
    "port": 25565,
    "players": 12,
    "is_online": True,
}

print("Server name:", server["name"])
print("Server game:", server["game"])

server["players"] = 20
server["max_players"] = 50
del server["port"]

if "is_online" in server:
    print("Server online:", server["is_online"])

for key, value in server.items():
    print(key, ":", value)

print("All info:", len(server))
