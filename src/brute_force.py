import itertools
import time

from common import load_songs, playlist_cost


def brute_force(songs):
    best_cost = float("inf")
    best_order = None

    for order in itertools.permutations(songs):
        cost = playlist_cost(order)

        if cost < best_cost:
            best_cost = cost
            best_order = list(order)

    return best_order


if __name__ == "__main__":
    filename = input("Enter the song file (example: songs_10_real_titles.json): ")
    songs = load_songs(filename)

    songs = songs[:10]
    print("Loaded", len(songs), "songs")

    start = time.perf_counter()
    best = brute_force(songs)
    seconds = time.perf_counter() - start

    print("Best cost:", playlist_cost(best))
    print("Time:", round(seconds, 4), "seconds")
    print()
    print("Best playlist order:")
    number = 1
    for song in best:
        print(number, song[0])
        number = number + 1
