import csv
import json
import random
import time
from pathlib import Path

from common import load_songs, playlist_cost
from brute_force import brute_force
from local_search import local_search, local_search_with_restarts
from genetic import run_genetic_algorithm
from brute_force import brute_force

import matplotlib
matplotlib.use("Agg") #saves images instead of opening window
import matplotlib.pyplot as plt

#settings
DEFAULT_FILE = "songs_100.json" 
SIZES = [5, 6, 7, 8, 9, 10, 20, 50, 100]
BRUTE_FORCE_MAX = 10 #the time complexity increase makes it not worth it
TRIALS = 10 #number of trial used to get averages
RESTARTS = 5 #for local search

GRAPH_DIR = Path(__file__).parent.parent  / "results" / "graphs"
RAW_DIR = Path(__file__).parent.parent  / "results" / "raw_data"


ALGORITHMS = {
    "Brute force": brute_force,
    "Local Search":local_search,
    #lamda allows for passing restarts without changing local_search
    "Local Search with Restarts":lambda songs: local_search_with_restarts(songs, RESTARTS),
    "Genetic":lambda songs: run_genetic_algorithm(songs)[0],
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
                n_trials = 1 #deterministic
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

def summarize(rows):
    """Average cost and time per (algorithm, n), and the % gap above the best known cost."""
    best_known = {}
    for r in rows:#checks for best known
        n = r["n"] 
        if n not in best_known or r["cost"] < best_known[n]:
            best_known[n] = r["cost"]
    summary = {} #average out each algorithms trials at n sizes
    for name in ALGORITHMS:
        for n in SIZES:
            costs = []
            times = []
            for r in rows:
                if r["algorithm"] == name and r["n"] == n:
                    costs.append(r["cost"])
                    times.append(r["seconds"])

                if len(costs) > 0:
                    avg_costs = sum(costs) / len(costs)
                    avg_time = sum(times) / len(times)
                    gap = 100 * (avg_costs - best_known[n]) / best_known[n]
                    summary[(name, n)] = (avg_costs, avg_time, gap)
    return summary

#charts

def make_chart(summary, metric_index, ylabel, title, filename, log_y=False):
    #https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html
    plt.rcParams.update({"font.size":16}) #increase font size
    #fig = whole image, plot_area = graph
    fig, plot_area = plt.subplots(figsize=(11, 6.5)) #sets up a blank chart and changes the text size relation to the chart
    for name in ALGORITHMS:
        #plot the points, leaving out sizes not used for the experiment
        x_values = []
        y_values = []
        for n in SIZES:
            if (name, n) in summary:
                x_values.append(n)
                y_values.append(summary[(name, n)][metric_index])

        if len(x_values) > 0:
            plot_area.plot(x_values, y_values, marker="o", linewidth=2.5, label=name)
    plot_area.set_xlabel("Playlist size(num songs)")
    plot_area.set_ylabel(ylabel)
    plot_area.set_title(title)
    if log_y:
        plot_area.set_yscale("log")
    plot_area.grid(True, alpha=0.3)
    plot_area.legend()
    fig.tight_layout() #stops labels from cutting off
    fig.savefig(GRAPH_DIR / filename, dpi=200)
    plt.close(fig) #free the memory

def main(data_file=None, sizes=SIZES, trials = TRIALS):
    if data_file is None:
        data_file = input(f"JSON file to load (press Enter for {DEFAULT_FILE}): ") or DEFAULT_FILE
    all_songs = load_songs(data_file)
    valid_sizes = [] #drop sizes too big for the file
    for n in sizes:
        if n <= len(all_songs):
            valid_sizes.append(n)
    sizes = valid_sizes
    print(f"Loaded {len(all_songs)} songs. Sizes: {sizes}. Trials: {trials}\n")

    rows = run_all(all_songs, sizes, trials)

    #save trial results to csv file
    with open(GRAPH_DIR / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["n", "algorithm", "trial", "cost", "seconds"])
        w .writeheader()
        w.writerows(rows)

    summary = summarize(rows)
    print(f"\n{'n':>4} {'algorithm':<24} {'avg cost':>10} {'avg sec':>10} {'gap %':>8}")
    for n in SIZES:
        for name in ALGORITHMS:
            if (name, n) in summary:
                c, t, g = summary[(name, n)]
                print(f"{n:>4} {name:<24} {c:>10.1f} {t:>10.4f} {g:>8.2f}")

    #seperates the information into the two graphs. 1, computational effort. 2. solution quality
    make_chart(summary, 1, "Average runtime (seconds, log scale)", 
               f"Runtime vs. playlist size (average of {trials} runs)",
               "runtime_vs_size.png", log_y=True)
    make_chart(summary, 2, "Gap above best known cost (%)",
               f"Solution quality vs. playlist size (average of {trials} runs)",
               "quality_vs_size.png")
    
    print("\nSaved results.csv, runtime_vs_size.png, quality_vs_size.png")

if __name__ == "__main__":
    main()