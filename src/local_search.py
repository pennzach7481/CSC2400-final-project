import random
import time

from common import load_songs, playlist_cost



def local_search(songs):
    """Start random, keep swapping two songs while it makes the playlist smoother."""
    current = songs[:]
    random.shuffle(current)
    improved = True
    while improved:
        improved = False
        for i in range(len(current)):
            for j in range(i + 1, len(current)):
                neighbor = current[:]
                neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
                if playlist_cost(neighbor) < playlist_cost(current):
                    current = neighbor
                    improved = True
    return current


def local_search_with_restarts(songs, restarts=10):
    """Run local search several times from random starts, keep the best."""
    best = local_search(songs)
    for _ in range(restarts - 1):
        result = local_search(songs)
        if playlist_cost(result) < playlist_cost(best):
            best = result
    return best


if __name__ == "__main__":
    # Ask for a file until one loads successfully
    while True:
        filename = input("Enter the JSON file to load (e.g. songs_50.json): ")
        try:
            songs = load_songs(filename)
            break
        except FileNotFoundError:
            print(f"Could not find '{filename}'. Check the name and try again.\n")

    print(f"Loaded {len(songs)} songs from {filename}\n")

    start = time.perf_counter()
    one_run = local_search(songs)
    one_run_time = time.perf_counter() - start
    print(f"Single run:    cost = {playlist_cost(one_run):.1f}   time = {one_run_time:.4f} sec")

    start = time.perf_counter()
    best = local_search_with_restarts(songs)
    restart_time = time.perf_counter() - start
    print(f"With restarts: cost = {playlist_cost(best):.1f}   time = {restart_time:.4f} sec")

    print("\nBest playlist order:")
    for n, (title, bpm, key, energy) in enumerate(best, 1):
        print(f"{n:>3}. {title:<28} {bpm:>5.0f} bpm  key {key:>2}  energy {energy:.2f}")
