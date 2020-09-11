"""Algorithm X with required and optional constraints and integer quotas."""

from collections import defaultdict
from itertools import combinations


class SetMultiCover:
    """Iterate over covers as lists of distinct choices.

    Map each choice to the constraints it covers. By default all constraints
    are required. With a nonempty must_satisfy, the remaining constraints
    are optional. A multiplicity (default 1) is an exact count for required
    constraints and an upper bound for optional ones.

    Search starts with initial_choices and stops extending a cover once all
    required constraints are satisfied. Optional-only rows are never added
    by search. Conflicting initial choices give no solutions.
    """

    def __init__(
        self, choices, initial_choices=(), multiplicities=None, must_satisfy=None
    ):
        self.rows = {row: tuple(dict.fromkeys(cols)) for row, cols in choices.items()}
        self.columns = defaultdict(set)
        for row, cols in self.rows.items():
            for col in cols:
                self.columns[col].add(row)

        quotas = multiplicities or {}
        if any(type(n) is not int or n < 1 for n in quotas.values()):
            raise ValueError("Multiplicities must be positive integers")
        required = dict.fromkeys(must_satisfy or ())
        if not required:
            required = dict.fromkeys(self.columns)
            required.update(dict.fromkeys(quotas))
        self.remaining = dict.fromkeys(self.columns, 1)
        self.remaining.update(dict.fromkeys(required, 1))
        self.remaining.update(quotas)
        self.required = required
        self._mandatory = frozenset(required)
        self.solution = []
        self._solutions = self._start(tuple(initial_choices))

    def __iter__(self):
        return self

    def __next__(self):
        return next(self._solutions)

    def _start(self, givens):
        for row in givens:
            if row not in self.rows or row in self.solution or not self._available(row):
                return
            self._select(row)
        yield from self._search()

    def _available(self, row):
        return all(self.remaining[col] for col in self.rows[row])

    def _search(self):
        if not self.required:
            yield self.solution.copy()
            return

        # Knuth's S heuristic. Fill a quota in one step so different
        # permutations of the same rows cannot produce duplicate covers.
        col = min(self.required, key=lambda c: len(self.columns[c]))
        needed = self.remaining[col]
        if len(self.columns[col]) < needed:
            return
        for group in combinations(self.columns[col], needed):
            changes = []
            for row in group:
                if needed > 1 and not self._available(row):
                    break
                changes.append(self._select(row))
            else:
                yield from self._search()
            for removed in reversed(changes):
                self._undo(removed)

    def _select(self, row):
        self.solution.append(row)
        # Remove the chosen row even if all its columns still have capacity.
        removed = {row}
        for col in self.rows[row]:
            self.remaining[col] -= 1
            if not self.remaining[col]:
                self.required.pop(col, None)
                removed.update(self.columns[col])
        for other in removed:
            for col in self.rows[other]:
                self.columns[col].remove(other)
        return removed

    def _undo(self, removed):
        for other in removed:
            for col in self.rows[other]:
                self.columns[col].add(other)
        for col in self.rows[self.solution.pop()]:
            if not self.remaining[col] and col in self._mandatory:
                self.required[col] = None
            self.remaining[col] += 1
