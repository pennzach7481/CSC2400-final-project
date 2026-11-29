# References

## Research and sources used

- Pauws, S., Verhaegh, W., & Vossen, M. (2006). *Fast Generation of Optimal Music Playlists
  using Local Search.* Proceedings of ISMIR 2006. https://archives.ismir.net/ismir2006/paper/000031.pdf
  Used for: showing that automatic playlist generation is NP-hard, the penalty-based cost
  idea (normalized differences between song attributes), local search with swap moves, and the
  finding that basic hill climbing falls into local optima, which motivates our restart experiment.
- Wikipedia, "Local search (optimization)". https://en.wikipedia.org/wiki/Local_search_(optimization)
  Used for: the general description of local search (moving between neighboring solutions).
- Wikipedia, "Brute-force search". https://en.wikipedia.org/wiki/Brute-force_search
  Used for: the description of exhaustive search.
- GeeksforGeeks, "Genetic Algorithms". https://www.geeksforgeeks.org/dsa/genetic-algorithms/
  Used for: the background on the genetic algorithm.
- Matplotlib, "matplotlib.pyplot.plot". https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html 
  Used for: the creation of the expermiments.py file.

## Libraries

- Python standard library (`json`, `itertools`, `random`, `time`, `csv`, `unittest`, `pathlib`)
- matplotlib (graphs only), see `requirements.txt`

## Data and tools

- Test data files were generated with Claude (Anthropic) on November 28, 2026. See the
  Test Inputs and Generative AI Statement sections of the README.
