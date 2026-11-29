"""Basic correctness tests. Run from the repository root:
    python -m unittest discover -s tests -t .
"""
import json
import random
import unittest
from pathlib import Path

from src.brute_force.brute_force import brute_force
from src.common import load_songs, playlist_cost
from src.local_search.local_search import local_search, local_search_with_restarts

EXPECTED = Path(__file__).parent / "expected_outputs" / "first8_optimal.json"


def is_valid_playlist(order, songs):
    """Valid = every song exactly once, no repeats, none missing."""
    return sorted(order) == sorted(songs)


class TestPlaylistAlgorithms(unittest.TestCase):
    def setUp(self):
        self.songs = load_songs("songs_10_real_titles.json")[:8]

    def test_loader_reads_json_with_source_note(self):
        self.assertEqual(len(load_songs("songs_50.json")), 50)

    def test_cost_matches_proposal_example(self):
        # BPM 90, 95, 125, 128 (same key/energy) -> 5 + 30 + 3 = 38
        s = [("a", 90, 1, 0.5), ("b", 95, 1, 0.5), ("c", 125, 1, 0.5), ("d", 128, 1, 0.5)]
        self.assertEqual(playlist_cost(s), 38)

    def test_brute_force_is_valid_and_optimal(self):
        best = brute_force(self.songs)
        self.assertTrue(is_valid_playlist(best, self.songs))
        expected = json.load(open(EXPECTED))
        self.assertAlmostEqual(playlist_cost(best), expected["optimal_cost"])

    def test_local_search_returns_valid_playlist(self):
        random.seed(1)
        for fn in (local_search, local_search_with_restarts):
            result = fn(self.songs)
            self.assertTrue(is_valid_playlist(result, self.songs))

    def test_local_search_never_beats_optimal(self):
        random.seed(2)
        optimal = playlist_cost(brute_force(self.songs))
        result = local_search_with_restarts(self.songs)
        self.assertGreaterEqual(playlist_cost(result), optimal - 1e-9)


if __name__ == "__main__":
    unittest.main()
