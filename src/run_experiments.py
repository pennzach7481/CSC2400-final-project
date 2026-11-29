"""Runs all algorithms across playlist sizes, saves raw data and two graphs.

Run from the repository root:   python -m src.run_experiments
Outputs: results/raw_data/results.csv, results/graphs/runtime_vs_size.png,
         results/graphs/quality_vs_size.png
"""
import csv
import random
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # save images without opening a window
import matplotlib.pyplot as plt

from src.brute_force.brute_force import brute_force
from src.common import load_songs, playlist_cost
from src.genetic.genetic import genetic_algorithm
from src.local_search.local_search import local_search, local_search_with_restarts

# ----------------------------- settings --------------------------------------
DATA_FILE = "songs_100.json"      # the first n songs of this file are used
SIZES = [5, 6, 7, 8, 9, 10, 20, 50, 100]
BRUTE_FORCE_MAX = 9               # brute force is skipped above this size
TRIALS = 30                       # trials per size for the randomized algorithms
RESTARTS = 10                     # restarts used by "Local search + restarts"
# -----------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "results" / "raw_data"
GRAPH_DIR = ROOT / "results" / "graphs"

ALGORITHMS = {
    "Brute force": brute_force,
    "Genetic algorithm": genetic_algorithm,
    "Local search": local_search,
    "Local search + restarts": lambda s: local_search_with_restarts(s, RESTARTS),
}


def run_all(sizes, trials):
    all_songs = load_songs(DATA_FILE)
    skipped = set()
    rows = []
    for n in sizes:
        songs = all_songs[:n]                      # same input for every algorithm
        for name, fn in ALGORITHMS.items():
            if name in skipped or (name == "Brute force" and n > BRUTE_FORCE_MAX):
                continue
            n_trials = 1 if name == "Brute force" else trials   # brute force is deterministic
            for t in range(n_trials):
                random.seed(1000 * n + t)          # reproducible randomness
                start = time.perf_counter()
                try:
                    order = fn(songs)
                except NotImplementedError:
                    print(f"Skipping '{name}': not implemented yet")
                    skipped.add(name)
                    break
                secs = time.perf_counter() - start
                rows.append({"n": n, "algorithm": name, "trial": t,
                             "cost": playlist_cost(order), "seconds": secs})
            else:
                print(f"n={n:<4} {name:<24} done", flush=True)
    return rows


def summarize(rows):
    """Average cost/time per (algorithm, n) and the gap vs best known cost."""
    best_known = {}
    for r in rows:
        best_known[r["n"]] = min(best_known.get(r["n"], float("inf")), r["cost"])
    groups = {}
    for r in rows:
        groups.setdefault((r["algorithm"], r["n"]), []).append(r)
    summary = {}
    for (name, n), rs in groups.items():
        avg_cost = sum(r["cost"] for r in rs) / len(rs)
        avg_time = sum(r["seconds"] for r in rs) / len(rs)
        gap = 100 * (avg_cost - best_known[n]) / best_known[n]
        summary[(name, n)] = (avg_cost, avg_time, gap)
    return summary


def make_graph(summary, metric_index, ylabel, title, filename, log_y=False):
    plt.rcParams.update({"font.size": 16})
    fig, ax = plt.subplots(figsize=(11, 6.5))
    for name in ALGORITHMS:
        pts = sorted((n, v[metric_index]) for (a, n), v in summary.items() if a == name)
        if pts:
            ax.plot([p[0] for p in pts], [p[1] for p in pts],
                    marker="o", linewidth=2.5, label=name)
    ax.set_xlabel("Playlist size (number of songs)")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    if log_y:
        ax.set_yscale("log")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(GRAPH_DIR / filename, dpi=200)
    plt.close(fig)


def main(sizes=SIZES, trials=TRIALS):
    rows = run_all(sizes, trials)

    with open(RAW_DIR / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["n", "algorithm", "trial", "cost", "seconds"])
        w.writeheader()
        w.writerows(rows)

    summary = summarize(rows)
    print(f"\n{'n':>4} {'algorithm':<24} {'avg cost':>10} {'avg sec':>10} {'gap %':>8}")
    for (name, n), (c, t, g) in sorted(summary.items(), key=lambda x: (x[0][1], x[0][0])):
        print(f"{n:>4} {name:<24} {c:>10.1f} {t:>10.4f} {g:>8.2f}")

    make_graph(summary, 1, "Average runtime (seconds, log scale)",
               f"Runtime vs. playlist size (average of {trials} runs)",
               "runtime_vs_size.png", log_y=True)
    make_graph(summary, 2, "Gap above best known cost (%)",
               f"Solution quality vs. playlist size (average of {trials} runs)",
               "quality_vs_size.png")
    print("\nSaved results/raw_data/results.csv and two graphs in results/graphs/")


if __name__ == "__main__":
    main()
