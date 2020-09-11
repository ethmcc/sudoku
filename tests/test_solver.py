import unittest
from itertools import islice

from examples.classic import GRID
from examples.n_queens import n_queens_problem
from sudoku import SetMultiCover, Sudoku


class SudokuTests(unittest.TestCase):
    def test_classic(self):
        solutions = Sudoku(GRID)
        board, = solutions
        self.assertEqual(str(board), """832157496
745396218
196284753
257831649
984672531
613549827
378415962
429763185
561928374""")
        self.assertEqual(solutions.to_grid(), board.to_grid())

    def test_snapshots(self):
        first, second = islice(Sudoku(), 2)
        self.assertNotEqual(first, second)
        grid = first.to_grid()
        grid[0][0] = 0
        self.assertNotEqual(first.to_grid(), grid)

    def test_conflicts(self):
        for rules, r, c, d in [
            ((), 0, 8, 1),
            (("king",), 3, 3, 1),
            (("knight",), 3, 4, 1),
            (("consecutive",), 2, 3, 2),
        ]:
            with self.subTest(rules=rules):
                grid = [[0] * 9 for _ in range(9)]
                grid[2][2] = 1
                grid[r][c] = d
                if not rules:
                    grid[0][0] = 1
                self.assertEqual(list(Sudoku(grid, *rules)), [])

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            Sudoku([[1]])
        with self.assertRaises(ValueError):
            Sudoku([[10] * 9] * 9)
        with self.assertRaises(ValueError):
            Sudoku(None, "unknown")


class CoverTests(unittest.TestCase):
    def test_queens(self):
        for n, count in [(2, 0), (4, 2), (8, 92)]:
            self.assertEqual(len(list(n_queens_problem(n))), count)

    def test_multiplicity(self):
        rows = {"a": "xy", "b": "xy", "c": "x"}
        covers = SetMultiCover(rows, multiplicities={"x": 2}, must_satisfy=["x"])
        self.assertCountEqual([sorted(c) for c in covers], [["a", "c"], ["b", "c"]])

    def test_initial_choices_and_optional_capacity(self):
        rows = {"a": "xy", "b": "xy", "c": "xy"}
        covers = SetMultiCover(rows, ["a"], {"x": 2, "y": 2}, ["x"])
        self.assertCountEqual([sorted(c) for c in covers], [["a", "b"], ["a", "c"]])
        self.assertEqual(list(SetMultiCover(rows, ["a", "b"])), [])

    def test_missing_required_constraint(self):
        self.assertEqual(list(SetMultiCover({"a": "x"}, must_satisfy=["y"])), [])
