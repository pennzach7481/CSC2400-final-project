import json
from pathlib import Path

def load_songs(filename):
    path = Path(__file__).resolve().parent.parent / "tests" / "test_inputs" / filename
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, dict):
        data = data["songs"]

    songs = []
    for item in data:
        title = item.get("title", item.get("name"))
        bpm = item,get("bpm", item.get("tempo"))
        key = item.get("key")
        energy = item.get("energy")
        if None in (title, bpm, key, energy):
            raise ValueError(f"Song is missing a field: {item}")
        songs.append((title, float(bpm), int(key), float(energy)))
    return songs


    def transition_cost(a, b):
        #Roughness of moving from song a to song b (lower will be smoother)
        return abs(a[1] - b[1]) + abs(a[2] - b[2]) + abs(a[3] - b[3]) * 100

    def playlist_cost(order):
        #Total transition cost across consecutive songs in a playlist.
        return sum(
            transition_cost(order[i], order[i + 1])
            for i in range(len(order) - 1)
        )