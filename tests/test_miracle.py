import unittest
from collections import Counter
from itertools import combinations
from pathlib import Path

from examples.miracle import GRID, RULES
from experiments.miracle import analyze, boards, pair_counts
from sudoku import Sudoku


class MiracleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.boards = list(boards())

    def test_original_enumeration(self):
        data = Path(__file__).with_name("data").joinpath("boards.txt").read_text()
        original = [tuple(map(int, "".join(b.split()))) for b in data.split("-----") if b.strip()]
        self.assertCountEqual(self.boards, original)
        self.assertEqual(len(set(self.boards)), 72)

    def test_counts(self):
        self.assertEqual(analyze(self.boards), {
            "boards": 72,
            "geometric_classes": 9,
            "including_inversion": 5,
            "solutions_per_puzzle": {0: 108000, 1: 87408, 2: 61128, 4: 5904},
            "unique_puzzles": 87408,
            "puzzle_classes": 10926,
            "unique_with_distinct_digits": 87408,
        })

    def test_minimum_clues(self):
        singles = Counter(clue for board in self.boards for clue in enumerate(board))
        self.assertEqual(len(singles), 729)
        self.assertEqual(set(singles.values()), {8})
        counts = pair_counts(self.boards)
        for board in self.boards:
            self.assertTrue(any(counts[p] == 1 for p in combinations(enumerate(board), 2)))
        for ((i, _), (j, _)), count in counts.items():
            if count == 1:
                self.assertNotEqual(i // 9, j // 9)
                self.assertNotEqual(i % 9, j % 9)

    def test_example(self):
        solution, = Sudoku(GRID, *RULES)
        self.assertEqual(solution.rows[0], (7, 1, 4, 2, 5, 8, 6, 9, 3))
