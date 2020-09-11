"""A two-clue Miracle Sudoku with a unique solution."""

from sudoku import Sudoku

RULES = ("king", "knight", "consecutive")
GRID = [[0] * 9 for _ in range(9)]
GRID[0][1] = 1
GRID[5][2] = 2

if __name__ == "__main__":
    for solution in Sudoku(GRID, *RULES):
        print(solution)
