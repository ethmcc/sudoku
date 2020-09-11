# Counting two-clue Miracle Sudoku puzzles

Run `python3 -m experiments.miracle` from the repository root. The experiment generates all 72 completed boards. The tests compare them with the [reference boards](../tests/data/boards.txt).

## How many solutions does each puzzle have?

A clue specifies a cell and its digit. A puzzle consists of two clues in distinct cells, in any order. There are 3,240 ways to choose two cells and 81 ways to fill them, giving 262,440 possible puzzles.

For each completed board, the experiment visits all 3,240 pairs of cells and records the digits in those cells. Each time a puzzle appears, its solution count increases by one. Puzzles that never appear have no solution.

| Solutions | Puzzles |
| ---: | ---: |
| 0 | 108,000 |
| 1 | 87,408 |
| 2 | 61,128 |
| 4 | 5,904 |
| Total | 262,440 |

## How many puzzles are distinct up to symmetry?

For each uniquely solvable puzzle, the experiment applies the eight symmetries of the square. It sorts the two clues in each transformed puzzle and uses the lexicographically smallest pair to represent the group. This gives **10,926** distinct puzzles up to rotations and reflections.

## What is the probability of a unique solution?

Choose two distinct cells uniformly. The probability depends on how the digits are chosen.

- **33.31%** if each digit is independently uniform from 1 through 9. There are 3,240 × 81 = 262,440 possible puzzles.
- **37.47%** if the digits must differ. There are 3,240 × 72 = 233,280 possible puzzles. All 87,408 uniquely solvable puzzles have different digits, so the numerator stays the same.

Both calculations include puzzles with no solution.
