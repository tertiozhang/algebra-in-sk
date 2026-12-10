"""A finite SK term for the series counting nonnegative representations."""
from math import gcd

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from natural_numbers import I, K, S, PLUS, app, numeral
from number_steps import ZERO
from transfer.terms import step

# A stream hands its first entry and its remaining stream to a reader.
RIGHT = S, K
TAIL = abstract("t", ("t", RIGHT))
PAD = abstract("th", app("h", ZERO, "t"))
ZEROS = abstract("gh", app("h", ZERO, ("g", "g")))
UNIT = abstract("h", app("h", I, (ZEROS, ZEROS)))
ZIP = abstract("gabh", app("h", app(PLUS, ("a", K), ("b", K)),
                            app("g", "g", ("a", RIGHT), ("b", RIGHT))))
EXTEND = abstract("gdt", app(ZIP, ZIP, "t", app("d", PAD, app("g", "g", "d", "t"))))
ALLOW = EXTEND, EXTEND
AT = abstract("nt", app("n", TAIL, "t", K))


def series(weights):
    out = UNIT
    for d in weights:
        assert d > 0
        out = app(ALLOW, numeral(d), out)
    return out


def count(weights, n, budget=500000):
    t = app(AT, numeral(n), series(weights), "f", "x")
    other = upper(t)
    for i in range(budget+1):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and upper(t) == other
            value = 0
            while isinstance(t, tuple) and t[0] == "f":
                t, value = t[1], value+1
            assert t == "x"
            return value, i
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: series readout budget exhausted")


def build():
    return dict(unit=fmt(UNIT).upper(), allow=fmt(ALLOW).upper(), at=fmt(AT).upper())


def direct(weights, n):
    if not weights:
        return int(n == 0)
    return sum(direct(weights[1:], n-j) for j in range(0, n+1, weights[0]))


def audit():
    assert [leaves(t) for t in (UNIT, ALLOW, AT)] == [54, 522, 19]
    cases = 0
    for weights, limit in [((), 3), ((5,), 11), ((3, 4), 17), ((4, 3), 17),
                           ((3, 4, 5), 14), ((4, 6), 14), ((1, 1), 6), ((5, 8), 67)]:
        for n in range(limit+1):
            assert count(weights, n)[0] == direct(weights, n)
            cases += 1
    print(cases, "SK coefficients")

    # Each nonnegative pair contributes once. No residue formula in this oracle.
    pairs = mirrors = 0
    for a in range(2, 25):
        for b in range(a+1, 25):
            if gcd(a, b) != 1:
                continue
            pairs += 1
            block = a*b
            ways = [0]*(6*block+1)
            for ax in range(0, len(ways), a):
                for n in range(ax, len(ways), b):
                    ways[n] += 1
            assert ways.count(0) == (a-1)*(b-1)//2
            assert all(x+1 == y for x, y in zip(ways, ways[block:]))
            for k in range(5):
                last = (k+1)*block-a-b
                assert ways[last] == k and min(ways[last+1:]) > k
                assert all(ways[i]+ways[last-i] == k+1 for i in range(last+1))
                mirrors += last+1
    print(pairs, "coprime pairs,", mirrors, "reflected positions")


if __name__ == "__main__":
    audit()
