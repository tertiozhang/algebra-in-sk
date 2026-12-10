"""Read a factor pair from the first positive column with nonzero residue."""
from itertools import combinations
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from forward_steps import AT, PAD, RIGHT, TAIL, UNIT, ZIP
from natural_numbers import I, K, NEXT, S, app, numeral
from number_remainder import REM, ZERO
from permutation_sign import read

# Step t -> Zip Zip t (Pad t). Each new position may be selected just once.
STEP = app(S, (ZIP, ZIP), PAD)
PASCAL = abstract("n", app("n", STEP, UNIT))
# Skip column zero. Stop at the first positive residue, including the right edge.
PICK = abstract("hjur", app("r", (K, app("h", "j", "r")), "u"))
TRY = abstract("nhgjt", app(PICK, "h", "j", app("g", (NEXT, "j"), (TAIL, "t")),
                            app(REM, ("t", K), "n")))
SPLIT = abstract("nh", app("n", app(TRY, "n", "h"), ZERO, I, (TAIL, (PASCAL, "n"))))


def build():
    return dict(pascal=fmt(PASCAL).upper(), split=fmt(SPLIT).upper())


def check_orbits(n, p):
    # Independent check on subsets grouped by rotation, with no binomial arithmetic.
    for j in range(1, p+1):
        short = set()
        for selected in combinations(range(n), j):
            row = tuple(i in selected for i in range(n))
            if any(row[d:]+row[:d] == row for d in range(1, n)):
                short.add(selected)
        expected = {tuple(range(i, n, n//p)) for i in range(n//p)} if j == p else set()
        assert short == expected


def audit():
    assert tuple(map(leaves, (STEP, PASCAL, SPLIT))) == (236, 297, 563)
    entries = 0
    for n in range(10):
        b = numeral(n)
        for j in range(n+2):
            t = app(AT, numeral(j), (PASCAL, b))
            assert read(t) == comb(n, j)
            entries += 1
        if n >= 2:
            pair = (SPLIT, b)
            p, r = (read((pair, h)) for h in (K, RIGHT))
            assert p == next(i for i in range(2, n+1) if n % i == 0)
            assert r == n//p
    for n in range(2, 17):
        check_orbits(n, next(i for i in range(2, n+1) if n % i == 0))
    for n in range(2, 501):
        p = next(i for i in range(2, n+1) if n % i == 0)
        assert all(comb(n, j) % n == 0 for j in range(1, p))
        assert comb(n, p) % n == n//p
    assert comb(6, 4) % 6 == 3 and 4*3 != 6
    print(entries, "SK entries, 8 SK pairs, rotation checks through 16, integer checks through 500")


if __name__ == "__main__":
    audit()
