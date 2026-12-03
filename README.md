# Playlist Ordering: Brute Force vs. Genetic Algorithm vs. Local Search

CSC 2400 — Design of Algorithms.

## Project Overview

**Problem.** Given a set of songs, find the order that makes a playlist flow as smoothly as
possible. Each song has a tempo (BPM), a musical key, and an energy level.

- **Input:** a list of songs, each with `title`, `bpm`, `key` (0–11), and `energy` (0–1).
- **Valid output:** an ordering that uses every song exactly once (no repeats, none missing).
- **Cost of a transition:** `|bpm difference| + |key difference| + 100 × |energy difference|`.
  A bigger jump between neighbors is a rougher transition.
- **Optimal solution:** the ordering with the **minimum total transition cost**.

**Example.** BPMs 90, 128, 95, 125: the order 90 → 95 → 125 → 128 costs 5 + 30 + 3 = 38, while
90 → 128 → 95 → 125 costs 38 + 33 + 30 = 101, so the first order is smoother.

**Research question.** How does playlist size affect the runtime and solution quality of brute
force, genetic, and local search algorithms? Does re-randomizing local search at each local
optimum improve the solution?

## Team Members

| Member | Responsibility |
|---|---|
| Angel Moncayo | Brute force algorithm |
| Zach Penn | Local search algorithm |
| Anderson Jones | Genetic algorithm |

## Algorithms

1. **Brute Force** (`src/brute_force/`): tries every one of the n! orderings, scores each by
   adding its n−1 transition costs, and keeps the cheapest. Guaranteed optimal, but it becomes
   impractical past about 10 songs (10! = 3,628,800 orderings). Time: O(n! · n).
2. **Genetic Algorithm** (`src/genetic/`): starts with a population of 80 random playlists, then it scores them based
   on their transition costs, and overtime it repeatedly improves them through selection, crossover, and mutation. It also uses elitism to preserve the two best playlists and stops once it reaches 35 generations if improvement doesn't show. There is a maximum of 250 generations and a time of O(G * P * n), G is the generations, P is the population size, and n is the number of songs.
3. **Local Search** (`src/local_search/`): starts from a random shuffle, repeatedly swaps two
   songs and keeps the swap only if total cost drops, and stops at a local optimum (no single
   swap helps). With restarts, it re-shuffles and repeats, keeping the best result. It is much
   faster than brute force but not guaranteed optimal. Time: O(n³) per pass in this simple
   version (O(n²) swaps, each rescored in O(n)). Based on the local search approach described
   in Pauws, Verhaegh & Vossen (2006); see `docs/references.md`.

All three algorithms score playlists with the same function, `playlist_cost` in `src/common.py`.

## Building and Running

**Requirements:** Python 3.8 or newer. Only the experiment graphs need an extra package:

```bash
pip install -r requirements.txt     # installs matplotlib
```

Run every command below **from the repository root** (the folder containing this README).
On some systems use `python3` instead of `python`.

```bash
cd src
python brute_force.py
python local_search.py
python genetic.py
python experiments.py
python common.py
```

Each program asks for an input file. Type a filename from `tests/test_inputs/`, for example
`songs_10_real_titles.json` or `songs_50.json`.

## Example Input and Output

Input (`tests/test_inputs/songs_10_real_titles.json`, shortened):

```json
{"_source": "...", "songs": [
  {"title": "Blinding Lights - The Weeknd", "bpm": 171, "key": 1, "energy": 0.80},
  {"title": "Sunflower - Post Malone", "bpm": 90, "key": 2, "energy": 0.48}
]}
```

Running `python .src\local_search` and entering when promted `songs_10_real_titles.json`:

```
Loaded 10 songs from songs_10_real_titles.json

Single run:    cost = 340.0   time = 0.0007 sec
With restarts: cost = 326.0   time = 0.0062 sec

Best playlist order:
  1. Someone Like You - Adele        67 bpm  key  9  energy 0.38
  2. Sunflower - Post Malone         90 bpm  key  2  energy 0.48
  ...
```

Results vary slightly between runs because local search starts from a random shuffle.

## Test Inputs

All files are in `tests/test_inputs/` and use the same format. `songs_50.json`,
`songs_100.json`, and `songs_1000.json` are **randomly generated** with fixed seeds (BPM 60–200,
key 0–11, energy 0–1, invented titles), so everyone gets identical data.
`songs_10_real_titles.json` has real song titles, but its BPM, key, and energy values are
approximations written from memory, **not measured values**. Each file has a `_source` note.
`tests/expected_outputs/first8_optimal.json` holds the brute-force optimum for the first 8
songs of the 10-song file, which the tests check against.

## Experimental Results

*Work in progress.*

- **Method:** the first n songs of `songs_100.json` for n = 5–10, 20, 50, 100. Every algorithm
  gets the same inputs. Brute force runs only up to 10 songs (our stopping limit) and once per
  size because it is deterministic. Randomized algorithms run 10 seeded trials per size and
  results are averaged.
- **Metrics (kept separate):** runtime in seconds (`time.perf_counter`), and solution quality as
  the percentage gap above the best known cost. Up to 10 songs the best known cost is the proven
  optimum from brute force; beyond that it is the lowest cost any run found, which is not a
  proven optimum.
- **Where to find results:** `results/raw_data/results.csv` (every trial) and
  `results/graphs/` (`runtime_vs_size.png`, `quality_vs_size.png`), created by
  `python .\src\experiments.py`.
  Also have `charted_results.png` in `results/graphs/`

[Add a summary of findings once the final experiment has been run.]

## Generative AI Statement

Generative AI was used in this project. **[Each member: confirm and edit this statement so it
is accurate for your own work, and follow the course AI policy.]**

- **Model/company:** Claude, by Anthropic.
- **Scope:** Claude helped with debugging and errors found in the local search script. - Zach
Claude created JSONs with example data to use in testing. - Zach
helped with the repository setup - Zach
helped with creation and debugging of experiments.py - Zach
helped with learning matplotlib - Zach


## Repository Layout

```
src/            brute_force.py, genetic.py, local_search.py, experiments.py, common.py
tests/          test_inputs/, expected_outputs/
results/        raw_data/ (CSV), graphs/ (PNG)
docs/           proposal.md, references.md
```
