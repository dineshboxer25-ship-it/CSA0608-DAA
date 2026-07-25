def insert_song(playlist, song):
    playlist = playlist.copy()
    playlist.append(song)

    i = len(playlist) - 2

    while i >= 0 and playlist[i][1] > song[1]:
        playlist[i + 1] = playlist[i]
        i -= 1

    playlist[i + 1] = song
    return playlist


playlist = [
    ("Intro",120),
    ("Chill Beat",210),
    ("Long Jam",340)
]

updated = insert_song(playlist, ("Quick Track",180))

print("Updated Playlist:")

for song in updated:
    print(song)
