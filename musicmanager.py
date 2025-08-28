import random
from collections import deque
import heapq

# ------------------------------
# Music Playlist Manager
# ------------------------------

# Initial Song Library
song_library = [
    ["Blinding Lights", "The Weeknd", "After Hours", 2019],
    ["Uptown Funk", "Mark Ronson", "Uptown Special", 2014],
    ["Bad Guy", "Billie Eilish", "When We All Fall Asleep, Where Do We Go?", 2019],
    ["Locked Out of Heaven", "Bruno Mars", "Unorthodox Jukebox", 2012],
    ["Shape of You", "Ed Sheeran", "Divide", 2017]
]

# Playlists dictionary {playlist_name: [songs]}
playlists = {}


def show_library():
    print("\n--- Music Library ---")
    for i, song in enumerate(song_library, 1):
        print(f"{i}. {song[0]} - {song[1]} ({song[2]}, {song[3]})")

def filter_by_artist(artist_name):
    print(f"\n--- Songs by {artist_name} ---")
    found = False
    for song in song_library:
        if song[1].lower() == artist_name.lower():
            print(f"{song[0]} ({song[2]}, {song[3]})")
            found = True
    if not found:
        print("No songs found for this artist.")

def add_song():
    title = input("Enter song title: ")
    artist = input("Enter artist: ")
    album = input("Enter album: ")
    year = input("Enter year: ")
    song_library.append([title, artist, album, int(year)])
    print(f"✅ '{title}' by {artist} added successfully!")

# ------------------------------
# Playlist Management
# ------------------------------

def create_playlist():
    name = input("Enter playlist name: ")
    if name in playlists:
        print("⚠ Playlist already exists!")
    else:
        playlists[name] = []
        print(f"✅ Playlist '{name}' created!")

def add_song_to_playlist():
    if not playlists:
        print("⚠ No playlists available. Create one first.")
        return
    show_library()
    song_index = int(input("Enter song number to add: ")) - 1
    if 0 <= song_index < len(song_library):
        song = song_library[song_index]
        playlist_name = input("Enter playlist name: ")
        if playlist_name in playlists:
            playlists[playlist_name].append(song)
            print(f"✅ Added '{song[0]}' to '{playlist_name}'")
        else:
            print("⚠ Playlist not found.")
    else:
        print("⚠ Invalid song number.")

def view_playlists():
    if not playlists:
        print("⚠ No playlists available.")
        return
    print("\n--- Playlists ---")
    for name, songs in playlists.items():
        print(f"\n🎶 {name}:")
        if songs:
            for i, song in enumerate(songs, 1):
                print(f"   {i}. {song[0]} - {song[1]}")
        else:
            print("   (empty)")

def remove_song_from_playlist():
    playlist_name = input("Enter playlist name: ")
    if playlist_name not in playlists:
        print("⚠ Playlist not found.")
        return
    if not playlists[playlist_name]:
        print("⚠ Playlist is empty.")
        return
    for i, song in enumerate(playlists[playlist_name], 1):
        print(f"{i}. {song[0]} - {song[1]}")
    song_index = int(input("Enter song number to remove: ")) - 1
    if 0 <= song_index < len(playlists[playlist_name]):
        removed_song = playlists[playlist_name].pop(song_index)
        print(f"✅ Removed '{removed_song[0]}' from '{playlist_name}'")
    else:
        print("⚠ Invalid selection.")

# ------------------------------
# Shuffle 
# ------------------------------

def recursive_shuffle(songs, shuffled=None):
    if shuffled is None:
        shuffled = []
    if not songs:  # Base case
        return shuffled
    index = random.randint(0, len(songs) - 1)
    chosen_song = songs.pop(index)
    shuffled.append(chosen_song)
    return recursive_shuffle(songs, shuffled)

def shuffle_playlist():
    if not playlists:
        print("⚠ No playlists available. Create one first.")
        return
    
    playlist_name = input("Enter playlist name to shuffle: ")
    if playlist_name not in playlists:
        print("⚠ Playlist not found.")
        return
    if not playlists[playlist_name]:
        print(f"⚠ Playlist '{playlist_name}' is empty.")
        return
    
    print(f"\n--- Shuffled Playlist: {playlist_name} (Recursive) ---")
    shuffled = recursive_shuffle(playlists[playlist_name][:])  # work on a copy
    for i, song in enumerate(shuffled, 1):
        print(f"{i}. {song[0]} - {song[1]} ({song[2]}, {song[3]})")

# ------------------------------
# Stacks & Queues
# ------------------------------

play_queue = deque()  
party_queue = []      
listening_history = []  

def add_to_queue(song_index):
    if 0 <= song_index < len(song_library):
        play_queue.append(song_library[song_index])
        print(f"🎶 '{song_library[song_index][0]}' added to play-next queue!")
    else:
        print("⚠ Invalid song number!")

def add_to_party(song_index, votes):
    if 0 <= song_index < len(song_library):
        heapq.heappush(party_queue, (-votes, song_library[song_index]))
        print(f"🎉 '{song_library[song_index][0]}' added to party mode with {votes} votes!")
    else:
        print("⚠ Invalid song number!")

def play_next():
    if party_queue:
        _, song = heapq.heappop(party_queue)
        print(f"▶ Playing from Party Mode: {song[0]} - {song[1]}")
    elif play_queue:
        song = play_queue.popleft()
        print(f"▶ Playing from Queue: {song[0]} - {song[1]}")
    else:
        song = random.choice(song_library)
        print(f"▶ Playing: {song[0]} - {song[1]}")
    listening_history.append(song)

def show_history():
    print("\n--- Listening History ---")
    if not listening_history:
        print("No songs played yet.")
    else:
        for i, song in enumerate(reversed(listening_history), 1):
            print(f"{i}. {song[0]} - {song[1]}")

# ------------------------------
# Main Menu
# ------------------------------

def main():
    while True:
        print("\n--- Music Playlist Manager ---")
        print("1. View All Songs")
        print("2. Filter Songs by Artist")
        print("3. Add Song to Library")
        print("4. Create Playlist")
        print("5. Add Song to Playlist")
        print("6. View Playlists")
        print("7. Remove Song from Playlist")
        print("8. Shuffle Playlist (Recursive)")
        print("9. Add Song to Play-Next Queue")
        print("10. Add Song to Party Mode (Priority Queue)")
        print("11. Play Next Song")
        print("12. Show Listening History")
        print("13. Exit")
        
        choice = input("Choose an option: ")

        if choice == "1":
            show_library()
        elif choice == "2":
            artist = input("Enter artist name: ")
            filter_by_artist(artist)
        elif choice == "3":
            add_song()
        elif choice == "4":
            create_playlist()
        elif choice == "5":
            add_song_to_playlist()
        elif choice == "6":
            view_playlists()
        elif choice == "7":
            remove_song_from_playlist()
        elif choice == "8":
            shuffle_playlist()
        elif choice == "9":
            show_library()
            index = int(input("Enter song number to queue: ")) - 1
            add_to_queue(index)
        elif choice == "10":
            show_library()
            index = int(input("Enter song number for party mode: ")) - 1
            votes = int(input("Enter number of votes: "))
            add_to_party(index, votes)
        elif choice == "11":
            play_next()
        elif choice == "12":
            show_history()
        elif choice == "13":
            print("Goodbye! 🎵")
            break
        else:
            print("⚠ Invalid choice, try again.")

# Run program
if __name__ == "__main__":
    main()
