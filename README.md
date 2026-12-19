# Sudoku and exact cover

How few clues does it take to solve a Sudoku? With three extra rules, **two clues can be enough**. This pure Python solver uses Algorithm X to find all 72 completed Miracle Sudoku boards and count the puzzles that lead to exactly one of them.

```text
Two clues        Only solution

.1. ... ...      714 258 693
... ... ...      369 714 258
... ... ...      825 369 714

... ... ...      471 825 369
... ... ...      936 471 825
..2 ... ...      582 936 471

... ... ...      147 582 936
... ... ...      693 147 582
... ... ...      258 693 147
```

In addition to the usual row, column and box constraints, equal digits cannot be a king's or knight's move apart. Horizontally or vertically adjacent digits cannot differ by one.

## Run it

From the repository root with Python 3.12 or later, run any of these commands. The examples and tests use only the standard library.

```sh
python3 -m examples.miracle
python3 -m examples.classic
python3 -m examples.n_queens
python3 -m experiments.miracle
python3 -m unittest discover -v
```

To use the package in another project, run `python3 -m pip install .` in a virtual environment.

```python
from sudoku import Sudoku

grid = [[0] * 9 for _ in range(9)]
grid[0][1] = 1
grid[5][2] = 2

for solution in Sudoku(grid, "king", "knight", "consecutive"):
    print(solution)
```

Use zero for blanks. Omit the rule names for classic Sudoku or combine any subset of them. Each result is an independent snapshot. Call `solution.to_grid()` for a mutable copy. A contradictory grid yields no solutions. Use `next(Sudoku(grid), None)` to stop at the first solution.

## How it works

The [Sudoku model](sudoku/variant_sudoku.py) represents a possible placement as a row of an exact cover matrix. Placing a 1 in the top left covers four required columns. It fills that cell and accounts for the 1 in the first row, first column and first box.

A forbidden pair of placements shares an **optional** column. The solver can cover that column zero or one times. This lets the same search handle all three variant rules. The [eight queens example](examples/n_queens.py) uses the same idea for diagonals.

The [set multicover solver](sudoku/multicover.py) uses Python sets to implement Algorithm X. It picks the required column with the fewest candidates, removes conflicting rows, then restores them on backtracking. For a column requiring multiple rows, it considers combinations to avoid counting different selection orders.

## Reproducing the investigation

[The experiment](experiments/miracle.py) solves the blank Miracle board, then counts the completions of every pair of clues. The [tests](tests/test_miracle.py) compare the full set of boards against the [reference boards](tests/data/boards.txt).

| Quantity | Count |
| --- | ---: |
| Completed boards | 72 |
| Up to rotations and reflections | 9 |
| Also allowing digit reversal (1 ↔ 9, 2 ↔ 8, …) | 5 |
| Two-clue puzzles with one solution | 87,408 |
| Such puzzles up to rotations and reflections | 10,926 |

Every single clue has eight completions. Every completed board has at least one pair of clues that determines it uniquely.

The [counting notes](experiments/README.md) explain how to group puzzles by symmetry and calculate the probability of a unique solution.
