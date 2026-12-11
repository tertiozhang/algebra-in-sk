"""First idempotent powers and the exact orbit under repeated d-th powering."""
from math import gcd, lcm

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from factorial_zeros import MAXIMUM
from idempotent_splits import MAKE, PROJECT, QUOT, construct
from natural_numbers import B, I, K, NEXT, app, numeral
from number_remainder import REM
from number_steps import P, ZERO
from partitions import number, reduce_both
from prime_readings import factors
from strong_divisibility import EQUAL, GCD
from zero_returns import ORDER, order


# At a fixed point n is the largest divisor of the original modulus coprime to a.
LAYER = abstract("an", app(QUOT, "n", app(GCD, "n", "a")))
more = app("g", "g", "a", app(QUOT, "n", "v"), (NEXT, "t"), "c")
ADVANCE = abstract("gantcv", app(EQUAL, "v", I, app("c", "t", "n"), more))
WALK = abstract("gantc", app(ADVANCE, "g", "a", "n", "t", "c", app(GCD, "n", "a")))
PEEL = abstract("an", app(WALK, WALK, "a", "n", ZERO))
UNIT = abstract("ua", app(EQUAL, "u", I, I, app(ORDER, "u", app(REM, "a", "u"))))
PROFILE = abstract("naf", app(PEEL, "a", "n", abstract("hu", app("f", "h", "u", app(UNIT, "u", "a")))))
FIRST = abstract("hl", app(B, "l", (NEXT, app(QUOT, (P, "h"), "l"))))
TARGET = abstract("nu", app(MAKE, app(QUOT, "n", "u"), "u"))

POWER = abstract("naj", app("j", app(PROJECT, "n", "a"), app(REM, I, "n")))

# Smallest t with d**t >= h, including t=0. Only d>=2 is admitted.
again = app("g", "g", "d", "h", (NEXT, "t"), app(B, "d", "x"))
CLIMB = abstract("gdhtx", app(LE, "h", "x", "t", again))
WAIT = abstract("dh", app(CLIMB, CLIMB, "d", "h", ZERO, I))
READ_CLOCK = abstract("dhfrc", app("f", app(MAXIMUM, app(WAIT, "d", "h"), "r"), "c", app(UNIT, "c", "d")))
TIMING = abstract("dhlf", app(PEEL, "d", "l", app(READ_CLOCK, "d", "h", "f")))


def peel(a, n):
    rounds = 0
    while (common := gcd(n, a)) > 1:
        n //= common
        rounds += 1
    return rounds, n


def unit_order(modulus, base):
    return 1 if modulus == 1 else order(modulus, base)


def profile(n, a):
    height, unit = peel(a, n)
    period = unit_order(unit, a)
    first = period * (1 + max(0, height - 1) // period)
    return height, unit, period, first, construct(n // unit, unit)


def timing(d, height, period):
    removed, coprime = peel(d, period)
    t, exponent = 0, 1
    while exponent < height:
        exponent *= d
        t += 1
    return max(t, removed), coprime, unit_order(coprime, d)


def universal(n):
    """Maximum prime exponent and the exponent of the unit group; empty defaults for 1."""
    height, period = 0, 1
    for p, k in factors(n):
        height = max(height, k)
        local = 2**(k-2) if p == 2 and k >= 3 else (p-1) * p**(k-1)
        period = lcm(period, local)
    return height, period


def orbit(initial, step):
    seen = {}
    x = initial
    while x not in seen:
        seen[x] = len(seen)
        x = step(x)
    return list(seen), seen[x]


def audit():
    pairs = paths = missed = fixed_misses = 0
    for n in range(1, 121):
        for a in range(n):
            h, u, period, first, target = profile(n, a)
            ordinary, tail = orbit(a, lambda x: x * a % n)
            assert max(1, h) == tail + 1 and period == len(ordinary) - tail
            assert [(i + 1, x) for i, x in enumerate(ordinary) if x * x % n == x] == [(first, target)]
            assert gcd(a, u) == gcd(u, n // u) == 1
            for d in range(2, 9):
                path, entry = orbit(a, lambda x: pow(x, d, n))
                begin, c, length = timing(d, h, period)
                assert (entry, len(path) - entry) == (begin, length)
                assert (target in path) == (c == 1)
                if c == 1:
                    assert path[begin] == target
                else:
                    missed += 1
                    fixed_misses += length == 1
                paths += 1
            pairs += 1
    print("Base/modulus pairs, stride orbits, misses, fixed-point misses:", pairs, paths, missed, fixed_misses)


def audit_universal():
    exceptions = []
    for n in range(1, 257):
        h, period = universal(n)
        predicted = period * (1 + max(0, h - 1) // period)
        # Direct comparison with the square tests the common exponent independently.
        first = next(k for k in range(1, n + 1)
                     if all(pow(a, 2*k, n) == pow(a, k, n) for a in range(n)))
        assert first == predicted
        targets = [pow(a, first, n) for a in range(n)]
        if first != period:
            exceptions.append(n)
        for d in (2, 3, 6):
            begin, c, _ = timing(d, h, period)
            # Every sequence has repeated a residue by time n.
            first_hits = []
            for a, target in enumerate(targets):
                path, _ = orbit(a, lambda x: pow(x, d, n))
                first_hits.append(path.index(target) if target in path else None)
            assert (None not in first_hits) == (c == 1)
            if c == 1:
                assert max(first_hits) == begin
    assert exceptions == [8, 24]
    print("Least common exponent and three global strides verified on 256 moduli; exceptions:", exceptions)


def build():
    terms = dict(layer=LAYER, unit=UNIT, first=FIRST, target=TARGET, timing=TIMING)
    return dict(terms={name: fmt(term).upper() for name, term in terms.items()},
                moduli={n: universal(n) for n in (3, 7, 8, 15, 24, 56)})


def audit_sk():
    costs = []

    def read(term, expected):
        out, steps = reduce_both(app(term, "f", "x"))
        assert number(out) == expected
        costs.append(steps)

    selectors = [abstract("xyz", v) for v in "xyz"]
    for n, a in ((1, 0), (3, 2), (4, 2), (6, 2), (7, 2)):
        h, u, period, first, target = profile(n, a)
        for selector, expected in zip(selectors, (h, u, period)):
            read(app(PROFILE, numeral(n), numeral(a), selector), expected)
    for n, a in ((1, 0), (3, 2), (4, 0), (6, 2), (8, 2), (12, 2), (24, 2), (56, 2), (45, 6)):
        h, u, period, first, target = profile(n, a)
        b = n
        for _ in range(h + 1):
            child = b // gcd(a, b)
            read(app(LAYER, numeral(a), numeral(b)), child)
            b = child
        read(app(UNIT, numeral(u), numeral(a)), period)
        read(app(FIRST, numeral(h), numeral(period)), first)
        read(app(TARGET, numeral(n), numeral(u), K, ZERO), target)
        for d in (2, 3):
            begin, c, length = timing(d, h, period)
            for selector, expected in zip(selectors, (begin, c, length)):
                read(app(TIMING, numeral(d), numeral(h), numeral(period), selector), expected)
    for n, a, k in ((1, 0, 1), (3, 2, 3), (7, 2, 3), (8, 2, 2), (8, 2, 4), (24, 2, 4), (56, 2, 3)):
        read(app(POWER, numeral(n), numeral(a), numeral(k)), pow(a, k, n))
    for n in (1, 3, 7, 8, 15, 24, 56):
        h, period = universal(n)
        smallest = period * (1 + max(0, h - 1) // period)
        read(app(FIRST, numeral(h), numeral(period)), smallest)
    print("Two-reducer readings and peak steps:", len(costs), max(costs))


if __name__ == "__main__":
    audit()
    audit_universal()
    audit_sk()
