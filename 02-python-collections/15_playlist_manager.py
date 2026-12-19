songs = [
    "Blinding Lights",
    "Numb",
    "Another Love",
    "Counting Stars",
    "Червона рута",
    "Believer"
]

songs.append("Два Дубки")
songs.insert(1, "Ойна Калина")

remove_song = songs.pop()
print("Видалено пісню:", remove_song)

user_song = input("Яку пісню шукаєте?: ")

if user_song in songs:
    print("Пісню", user_song, "знайдено!")
else:
    print("Пісню", user_song, "не знайдено!")

print("Загальна кількість пісень:", len(songs))

for song in songs:
    if len(song) > 5:
        print(song)

songs.sort()
