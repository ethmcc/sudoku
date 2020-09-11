"""Count Miracle Sudoku boards and puzzles directly from the solver."""

from collections import Counter
from itertools import combinations
from math import comb

from sudoku import Sudoku


def boards():
    for solution in Sudoku(None, "king", "knight", "consecutive"):
        yield tuple(d for row in solution.rows for d in row)


def symmetries():
    """Each permutation maps old cell indices to their transformed indices."""
    cells = tuple(range(81))
    for _ in range(4):
        yield cells
        yield tuple(i + 8 - 2 * (i % 9) for i in cells)  # Reflect horizontally.
        cells = tuple(9 * (i % 9) + 8 - i // 9 for i in cells)


TRANSFORMS = tuple(symmetries())


def canonical(clues, invert=False):
    """Represent a puzzle by its smallest transformed set of (cell, digit) pairs."""
    images = []
    for transform in TRANSFORMS:
        images.append(sorted((transform[i], d) for i, d in clues))
        if invert:
            images.append(sorted((transform[i], 10 - d) for i, d in clues))
    return tuple(min(images))


def pair_counts(solutions):
    """Each board contributes each unordered clue pair exactly once."""
    return Counter(
        pair for board in solutions for pair in combinations(enumerate(board), 2)
    )


def analyze(solutions):
    counts = pair_counts(solutions)
    unique = [pair for pair, count in counts.items() if count == 1]
    histogram = Counter(counts.values())
    histogram[0] = comb(81, 2) * 9**2 - len(counts)
    return {
        "boards": len(solutions),
        "geometric_classes": len({canonical(tuple(enumerate(b))) for b in solutions}),
        "including_inversion": len(
            {canonical(tuple(enumerate(b)), invert=True) for b in solutions}
        ),
        "solutions_per_puzzle": dict(sorted(histogram.items())),
        "unique_puzzles": len(unique),
        "puzzle_classes": len({canonical(pair) for pair in unique}),
        "unique_with_distinct_digits": sum(a != b for (_, a), (_, b) in unique),
    }


if __name__ == "__main__":
    results = analyze(list(boards()))
    for name, value in results.items():
        print(f"{name}: {value}")
    cells = comb(81, 2)
    print(f"Independent digits: {results['unique_puzzles'] / (cells * 81):.2%}")
    print(f"Different digits: {results['unique_with_distinct_digits'] / (cells * 72):.2%}")
