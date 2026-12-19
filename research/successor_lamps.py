"""Recover a prime name from obstructions to power-free successors."""
from functools import cache
from math import gcd

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, app, numeral
from prime_rotations import wheel
from sk_engine import reduce_both

CASES = ((2, 2), (3, 2), (5, 2), (2, 3), (3, 3))
BLOCK = abstract("wat", ("w", app(B, "a", "t")))
LIMIT = 100000


@cache
def dial(q):
    # The last position tests q | at + 1.
    return wheel((0,)*(q-1)+(1,), "table")


@cache
def free(n, k):
    # An independent check using all possible bases, not just primes.
    d = 2
    while d**k <= n:
        if n % d**k == 0:
            return False
        d += 1
    return True


def obstruction(q):
    units = [i for i in range(1, q) if gcd(i, q) == 1]
    # Two periods of candidate rows. Quotient by the set of inputs blocked.
    patterns = {}
    for a in range(1, 2*q+1):
        blocked = tuple(t for t in units if (a*t+1) % q == 0)
        if blocked:
            patterns.setdefault(blocked, a)
    assert set(patterns) == {(i,) for i in units}
    return units, {col: a for (col,), a in patterns.items()}


def witnesses(p, k, budget):
    q = p**k
    units, owner = obstruction(q)
    missing = set(units)
    found = {}
    for t in range(1, budget+1):
        if t % p == 0:
            continue
        # A solution after removing one row must lie in its private column.
        a = owner[t % q]
        if a in missing and all(free(b*t+1, k) for b in units if b != a):
            found[a] = t
            missing.remove(a)
            if not missing:
                break
    return units, found, missing


def terms():
    cases = []
    for p, k in CASES:
        units, found, unknown = witnesses(p, k, 2000)
        assert not unknown
        cases.append(dict(p=p, k=k, units=units, witnesses=[found[a] for a in units],
                          dial=fmt(dial(p**k)).upper()))
    return dict(block=fmt(BLOCK).upper(), cases=cases)


def read(q, a, t):
    program = app(BLOCK, dial(q), numeral(a), numeral(t), "blocked", "clear")
    out, cost = reduce_both(program, LIMIT)
    assert out in ("blocked", "clear")
    return out == "blocked", cost


def verify():
    local = full = peak = 0
    for p, k in CASES:
        q = p**k
        units, found, unknown = witnesses(p, k, 2000)
        assert not unknown and len(units) == (p-1)*p**(k-1)
        assert set(found) == set(units)
        assert all(a % p for a in units)
        for a in units:
            row = []
            for t in units:
                hit, steps = read(q, a, t)
                local += 1
                peak = max(peak, steps)
                assert hit == ((a*t+1) % q == 0)
                if hit:
                    row.append(t)
            assert row == [found[a] % q]
        for omitted, t in found.items():
            assert t % p and (omitted*t+1) % q == 0
            for a in units:
                n = a*t+1
                assert free(n, k) == (a != omitted)
                if k == 2 and p <= 3:
                    # Full square test in the small examples, n <= 129.
                    blocked = False
                    assert n <= 129
                    for r in (2, 3, 5, 7, 11):
                        hit, steps = read(r*r, a, t)
                        full += 1
                        peak = max(peak, steps)
                        blocked |= hit
                    assert blocked == (a == omitted)
        print("prime", p, "power", k, "width", len(units),
              "largest first witness", max(found.values()))
    assert witnesses(3, 2, 15)[2] == {5}
    assert witnesses(3, 2, 16)[1][5] == 16
    print("local SK checks", local, "additional square tests", full, "peak", peak)


if __name__ == "__main__":
    verify()
