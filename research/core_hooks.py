"""Decide forced hook lengths and construct a partition witnessing each unforced one."""
from collections import Counter
from itertools import combinations
from math import comb, gcd

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from forward_steps import AT, TAIL, ZEROS, series
from natural_numbers import I, K, app, numeral
from number_steps import ZERO
from partitions import partitions
from rational_paths import PAIR
from ruler_distances import COUNT, OVERLAP, read

# A Church count becomes a selector: zero selects the second branch.
POSITIVE = abstract("n", app("n", (K, K), ZERO))
BLANK = ZEROS, ZEROS
push = abstract("grv", app("g", (TAIL, "r"), app(PAIR, (POSITIVE, ("r", K)), "v")))
# Reverse the first h reachability flags into bead positions 1 through h.
WITNESS = abstract("hr", app(PAIR, ZERO, app("h", push, (K, I), "r", BLANK)))
# A length-d hook ends at a bead with an empty position d steps before it.
HITS = abstract("ndr", app(SUB, app(COUNT, "n", app("d", TAIL, "r")),
                            app(COUNT, "n", app(OVERLAP, "d", "r"))))


def rows_from_beads(beads):
    """Invert the positive first-column hook lengths of a partition."""
    ordered = sorted(beads, reverse=True)
    return tuple(x - len(ordered) + i + 1 for i, x in enumerate(ordered))


def hooks(rows):
    """Read every cell directly in the diagram, independently of bead differences."""
    return Counter(width - j + sum(w > j for w in rows[i+1:])
                   for i, width in enumerate(rows) for j in range(width))


def sums(steps, bound):
    reachable = {0}
    for n in range(1, bound + 1):
        if any(n - step in reachable for step in steps):
            reachable.add(n)
    return reachable


def ideals(steps, gaps):
    """Include a gap only after its mandatory smaller predecessors were included."""
    states = [frozenset()]
    for x in sorted(gaps):
        needed = {x - d for d in steps if x >= d}
        states += [beads | {x} for beads in states if needed <= beads]
    return states


def audit_diagrams():
    total = 0
    for n in range(17):
        for ascending in partitions(n):
            rows = ascending[::-1]
            beads = {width + len(rows) - i - 1 for i, width in enumerate(rows)}
            assert rows_from_beads(beads) == rows
            differences = Counter(b - y for b in beads for y in range(b) if y not in beads)
            assert differences == hooks(rows)
            total += 1
    return total


def audit_implications():
    count = witnesses = 0
    for size in range(1, 8):
        for steps in combinations(range(2, 9), size):
            reachable = sums(steps, 24)
            for h in range(1, 25):
                count += 1
                if h in reachable:
                    continue
                beads = {h - s for s in reachable if s < h}
                lengths = hooks(rows_from_beads(beads))
                assert lengths[h] > 0 and all(lengths[d] == 0 for d in steps)
                witnesses += 1
    return count, witnesses


def audit_catalogues():
    # For coprime a,b every gap is at most ab-a-b. Anderson's count is independent.
    counts = {}
    for a in range(2, 8):
        for b in range(a+1, 11):
            if gcd(a, b) != 1:
                continue
            last = a*b - a - b
            gaps = set(range(1, last+1)) - sums((a,b), last)
            shapes = ideals((a,b), gaps)
            assert len(shapes) == comb(a+b, a)//(a+b)
            assert len(set(shapes)) == len(shapes)
            assert all(not (hooks(rows_from_beads(beads)).keys() & {a,b}) for beads in shapes)
            counts[a,b] = len(shapes)
    expected = {(), (1,), (2,), (1,1), (3,1,1)}
    assert {rows_from_beads(s) for s in ideals((3,4), (1,2,5))} == expected
    return counts


def audit_sk():
    observations = []
    def check(term, expected):
        value, cost = read(term)
        assert value == expected
        observations.append(cost)

    for steps in ((3,4), (4,6), (3,5)):
        reachable = sums(steps, 9)
        stream = series(steps)
        for h in range(1, 10):
            check(app(POSITIVE, app(AT, numeral(h), stream), I, ZERO), int(h in reachable))
            if h in reachable:
                continue
            witness = app(WITNESS, numeral(h), stream)
            beads = {h - s for s in reachable if s < h}
            for x in range(h+2):
                check(app(AT, numeral(x), witness, I, ZERO), int(x in beads))
            lengths = hooks(rows_from_beads(beads))
            for d in sorted({h, *steps}):
                check(app(HITS, numeral(h+1), numeral(d), witness), lengths[d])
    return len(observations), max(observations)


def build():
    return {name: fmt(term).upper() for name, term in
            (("positive", POSITIVE), ("witness", WITNESS), ("hits", HITS))}


if __name__ == "__main__":
    print("direct diagrams:", audit_diagrams())
    print("implications and explicit witnesses:", audit_implications())
    counts = audit_catalogues()
    print("coprime catalogues:", len(counts), "total diagrams:", sum(counts.values()))
    print("two-reducer observations and peak steps:", audit_sk())
