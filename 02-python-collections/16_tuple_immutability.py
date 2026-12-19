game_settings = ("1920x1080", "Ultra", 144, True)

print("Resolution:", game_settings[0])
print("Graphics:", game_settings[1])
print("Number of settings:", len(game_settings))

if "Ultra" in game_settings:
    print("Ultra graphics are enabled!")

for setting in game_settings:
    print(setting)

# This assignment intentionally raises TypeError:
# tuple elements cannot be reassigned after creation.
game_settings[0] = "2560x1440"
