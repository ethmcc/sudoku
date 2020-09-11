"""Encode 9×9 Sudoku as an exact cover with optional conflict constraints."""

from dataclasses import dataclass
from itertools import product

from .multicover import SetMultiCover

CELLS = range(9)
DIGITS = range(1, 10)
MOVES = {
    "king": ((1, 1), (1, -1)),  # Rows and columns already forbid straight moves.
    "knight": ((1, 2), (1, -2), (2, 1), (2, -1)),
    "consecutive": ((1, 0), (0, 1)),
}


def _choices(rules):
    rows = {
        (r, c, d): [
            ("cell", r, c),
            ("row", r, d),
            ("column", c, d),
            ("box", 3 * (r // 3) + c // 3, d),
        ]
        for r, c, d in product(CELLS, CELLS, DIGITS)
    }
    required = dict.fromkeys(col for cols in rows.values() for col in cols)

    # Each forbidden pair shares an optional column. Either endpoint can
    # be selected, but selecting both would cover the column twice.
    for rule in dict.fromkeys(rules):
        if rule not in MOVES:
            raise ValueError(f"Unknown Sudoku rule: {rule!r}")
        for first, cols in rows.items():
            r, c, d = first
            neighbors = (d - 1, d + 1) if rule == "consecutive" else (d,)
            for dr, dc in MOVES[rule]:
                for digit in neighbors:
                    second = (r + dr, c + dc, digit)
                    if second in rows:
                        conflict = (first, second)
                        cols.append(conflict)
                        rows[second].append(conflict)
    return rows, required


@dataclass(frozen=True)
class Solution:
    """An independent snapshot of a completed board."""

    rows: tuple[tuple[int, ...], ...]

    def __str__(self):
        return "\n".join("".join(map(str, row)) for row in self.rows)

    def to_grid(self):
        return [list(row) for row in self.rows]


class Sudoku:
    """Iterate over solutions. Use zero for blanks, or omit the grid entirely.

    Additional rules are 'king', 'knight' and 'consecutive'. A well-formed
    grid with conflicting givens has no solutions.
    """

    def __init__(self, grid=None, *rules):
        givens = []
        if grid is not None and len(grid):
            if len(grid) != 9 or any(len(row) != 9 for row in grid):
                raise ValueError("Expected a 9×9 grid")
            for r, c in product(CELLS, CELLS):
                digit = grid[r][c]
                if type(digit) is not int or not 0 <= digit <= 9:
                    raise ValueError("Grid entries must be integers from 0 to 9")
                if digit:
                    givens.append((r, c, digit))
        rows, required = _choices(rules)
        self._covers = SetMultiCover(rows, givens, must_satisfy=required)
        self._last = None

    def __iter__(self):
        return self

    def __next__(self):
        cover = next(self._covers)
        grid = [[0] * 9 for _ in CELLS]
        for r, c, digit in cover:
            grid[r][c] = digit
        self._last = Solution(tuple(map(tuple, grid)))
        return self._last

    def to_grid(self):
        """Return the latest solution for compatibility with the original demo."""
        if self._last is None:
            raise ValueError("No solution has been yielded yet")
        return self._last.to_grid()
