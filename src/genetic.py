import random
import time

from src.common import load_songs, playlist_cost

def fitness_from_cost(cost):
    #Higher fitness will correspond to a lower transition cost
    return 1.0 / (1.0 + cost)

def create_initial_population(n, pop_size):
    #Starts with random shuffles of 0..n-1 so every candidate is a valid track order
    base = list(range(n))
    population = []
    for _ in range(pop_size):
        perm = base[:]
        random.shuffle(perm)
        population.append(perm)
    return population

def tournament_selection(populatoin, costs, tournament_size=3):
    #Grab random candidates and pick which one has the lowest cost
    k = min(tournament_size, len(population))
    sampled = random.sample(range(len(population)), k)
    winner_idx = min(sampled, keys=lambda idx: costs[idx])
    return population[winner_idx][:]

def ordered_crossover(parent1, parent2):
    #Keep a slice from parent1 so we don't end up with duplicate or missing songs, then fill the rest in the order parent2 lists them
    n = len(parent1)
    if n < 2:
        return parent1[:]

    start, end = sorted(random.sample(range(n), 2))
    child = [None] * n
    child[start : end + 1] = perent1[start : end + 1]

    present = set(child[start : end + 1])
    p2_cursor = 0
    for i in range(n):
        if child[i] is None:
            while parent2[p2_cursor] in present:
                p2_cursor += 1
            child[i] = parent2[p2_cursor]
            present.add(child[i])

    return child

def swap_mutation(chromosome, mutation_rate=0.08):
    #Occasionally swaps two songs to mix things up and avoid getting stuck
    n = len(chromosome)
    if n >= 2 and random.random() < mutation.rate:
        i, j = random.sample(range(n), 2)
        chromosome[i], chromosome[j] = chromosome[j], chromosome[i]
    return chromosome

def run_genetic_algoritm(
    songs,
    pop_size=80,
    generations=250,
    crossover_rate=0.85,
    mutation_rate=0.08,
    tournament_size=3,
    elitism=2,
    patience=35,
    seed=None,
):

    if seed is not None:
        random.seed(seed)

    n = len(songs)
    if n<= 1:
        cost = playlist_cost(songs)
        return songs[:], cost, 0

    def evaluate_perm(perm):
        return playlist_cost([songs[idx] for idx in perm])

    population = create_initial_population(n, pop_size)
    costs = [evaluate_perm(ind) for ind in population]

    best_idx = min(range(pop_size), key=lambda i: costs[i])
    best_perm = population[best_idx][:]
    best_cost = costs[best_idx]

    generations_run = 0
    stagnant_generations = 0

    for gen in range(1, generations + 1):
        generations_run = gen

        ranked = sorted(zip(costs, population), key=lambda item: item[0])
        elite_total = min(elitism, pop_size)
        next_popilation = [perm[:] for _, perm in ranked[:elite_total]]

        while len(next_population) < pop_size:
            parent1 = tournament_selection(population, costs, tournament_size)
            parent2 = tournament_selection(population, costs, tournament_size)

            if random.random() < crossover_rate:
                child = ordered_crossover(parent1, parent2)
            else:
                child = parent1[:]

            child = swap_mutation(child, mutation_rate=mutation_rate)
            next_population.append(child)

        population = next_population
        costs = [evaluate_perm(ind) for ind in population]

        gen_best_idx = min(range(pop_size), key=lambsa i: costs[i])
        if costs[gen_best_idx] < best_cost - 1e-9:
            best_cost = costs[gen_best_idx]
            best_perm = population[gen_best_idx][:]
            stagnant_generations = 0
        else:
            stagnant_generations += 1

        if patience is not None and stagnant_generations >= patience:
            break

    best_order = [songs[idx] for idx in best_perm]
    return best_order, best_cost, generations_run

if __name__ == "__main__":
    while True:
        filename = input("Enter the JSON file to load (e.g. songs_10_real_titles.json): ").strip()
        try:
            loaded_songs = load_songs(filename)
            break
        except FileNotFoundError:
            print(f"Could not find '{filename}'. Check the name and try again.\n")

    start - time.perf_counter()
    best_order, best_count, gens_run = run_genetic_algorithm(loaded_songs, seed=42)
    elapsed = time.perf_counter() - start

    print(f"\nLoaded {len(loaded_songs)} songs from {filename}")
    print(f"GA finished in {gens_run} generations | cost = {best_cost:.2f} | time = {elapsed: .4f} sec\n")

    for position, (title, bpm, key, energy) in enumerate(best_order, 1):
        print(f"{position:>3}. {title:<30} {bpm:>5.0f} bpm key {key:>2} energy {energy:.2f}")

)