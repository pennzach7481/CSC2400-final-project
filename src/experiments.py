import csv
import itertools
import json
import random
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

#settings
DEFAULT_FILE = "songs_100.json" 
SIZES = [5, 6, 7, 8, 9, 10, 20, 50, 100]
BRUTE_FORCE_MAX = 9 #the time complexity increase makes it not worth it
TRIALS = 10 #number of trial used to get averages
RESTARTS = 5 #for local search

#import data and get the cost
def load_songs(filename):
    path = Path(__file__).parent.parent / "tests" / "test_inputs" / filename
    with open(path) as f:
            data = json.load(f)
        # Files can be a plain list of songs, or an object like
        # {"_source": "note about where the data came from", "songs": [...]}
    if isinstance(data, dict):
        data = data["songs"]

    return [(s.get("title", s.get("name")), float(s.get("bpm", s.get("tempo"))),
             int(s["key"]), float(s["energy"])) for s in data]

def transition_cost(a, b):
    """How rough the jump is from song a to song b (smaller = smoother)."""
    return abs(a[1] - b[1]) + abs(a[2] - b[2]) + abs(a[3] - b[3]) * 100

def playlist_cost(order):
    """Total cost of a playlist = sum of every song-to-song transition."""
    return sum(transition_cost(order[i], order[i + 1]) for i in range(len(order) - 1))

#Algorithms 

'''
Brute Force
'''

'''
Genetic
'''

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

def local_search_with_restarts(songs, restarts=RESTARTS):
    """Run local search several times from random starts, keep the best."""
    best = local_search(songs)
    for _ in range(restarts - 1):
        result = local_search(songs)
        if playlist_cost(result) < playlist_cost(best):
            best = result
    return best

ALGORITHMS = {
    #"Brute force": brute_force,
    "Local Search":local_search,
    "Local Search with Restarts":local_search_with_restarts,
    #"Genetic":genetic,
}

#experiments

def run_all(all_songs,sizes,trials):
    rows = []
    for n in sizes:
        songs = all_songs[:n] #means songs up to n
        for name, fn in ALGORITHMS.items(): #fn is for function
            if name == "Brute force" and n > BRUTE_FORCE_MAX:
                continue #skip to next algorithm
            if name == "Brute force":
                n_trials = 1
            else:
                n_trials = trials
            for t in range(n_trials):
                random.seed(1000 * n + t) #reproducable randomness
                start = time.perf_counter()
                order = fn(songs)
                secs = time.perf_counter() - start
                rows.append({"n":n, "algorithm":name, "trial":t, "cost":playlist_cost(order), "seconds": secs})
            print(f"n={n} {name} done") #prints a done message for each algorithm
    return rows

