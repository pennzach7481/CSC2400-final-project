"""Shared code used by ALL three algorithms, so they solve the same problem
and are scored by exactly the same cost function."""
import json
from pathlib import Path

TEST_INPUTS = Path(__file__).resolve().parent.parent / "tests" / "test_inputs"


def load_songs(filename):
    """Read a JSON file and return a list of (title, bpm, key, energy) tuples.

    The file is either a list of songs or {"_source": "...", "songs": [...]}.
    Each song looks like {"title": "Song Name", "bpm": 120, "key": 5, "energy": 0.7}.
    "name" works instead of "title" and "tempo" instead of "bpm" (Spotify's names).
    Files are looked up in tests/test_inputs/ first, then as a normal path.
    """
    path = TEST_INPUTS / filename
    if not path.exists():
        path = Path(filename)
    with open(path) as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data["songs"]

    songs = []
    for item in data:
        title = item.get("title", item.get("name"))
        bpm = item.get("bpm", item.get("tempo"))
        key = item.get("key")
        energy = item.get("energy")
        if None in (title, bpm, key, energy):
            raise ValueError(f"Song is missing a field: {item}")
        songs.append((title, float(bpm), int(key), float(energy)))
    return songs


def transition_cost(a, b):
    """How rough the jump is from song a to song b (smaller = smoother)."""
    return abs(a[1] - b[1]) + abs(a[2] - b[2]) + abs(a[3] - b[3]) * 100


def playlist_cost(order):
    """Total cost of a playlist = sum of every song-to-song transition."""
    return sum(transition_cost(order[i], order[i + 1]) for i in range(len(order) - 1))


def ask_for_songs():
    """Prompt until a JSON file loads. Returns (songs, filename)."""
    while True:
        filename = input("Enter the JSON file to load (e.g. songs_50.json): ")
        try:
            return load_songs(filename), filename
        except FileNotFoundError:
            print(f"Could not find '{filename}'. Check the name and try again.\n")
