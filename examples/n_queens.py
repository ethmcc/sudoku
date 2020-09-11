"""Cover every rank and file exactly once and each diagonal at most once."""

from itertools import product

from sudoku import SetMultiCover


def n_queens_problem(n=8):
    rows = {
        (i, j): [("rank", i), ("file", j), ("down", i - j), ("up", i + j)]
        for i, j in product(range(n), repeat=2)
    }
    required = product(("rank", "file"), range(n))
    return SetMultiCover(rows, must_satisfy=required)


if __name__ == "__main__":
    print(f"Eight queens: {sum(1 for _ in n_queens_problem())} solutions")
