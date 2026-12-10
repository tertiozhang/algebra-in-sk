"""Intersect two schedules as closed SK terms. Positive periods and canonical phases."""
from itertools import product
from math import lcm

from analyze import fmt
from clock_bit import abstract, leaves
from euclid import EUCLID
from natural_numbers import B, K, PLUS, app, numeral
from number_division import DIV
from number_remainder import REM
from number_steps import P, ZERO
from partitions import number, reduce_both

CLOCK = abstract("amhz", app("h", "a", "m"))
NEVER = ZERO
# A natural representative of b-a modulo n, also valid when n = 1.
GAP = abstract("nab", app(PLUS, app(B, (P, "n"), "a"), "b"))
offset = app(REM, app(B, "u", "q"), "l")
hit = app("h", app(PLUS, "a", app(B, "m", offset)), app(B, "m", "l"))
FINISH = abstract("hzamluqr", app("r", (K, "z"), hit))
USE = abstract("hzamncduv", app(DIV, "c", "d",
               app(FINISH, "h", "z", "a", "m", app(DIV, "n", "d", K), "u")))
use = app(USE, "h", "z", "a", "m", "n")
ALIGN = abstract("hzambn", app(EUCLID, "m", "n",
                 (use, app(GAP, "n", "a", "b")), (use, app(GAP, "n", "b", "a"))))
OPEN = abstract("yhzam", app("y", app(ALIGN, "h", "z", "a", "m"), "z"))
MEET = abstract("xyhz", app("x", app(OPEN, "y", "h", "z"), "z"))
READ = abstract("tfxam", app("t", app("a", "f", "x"), app("m", "f", "x")))


def clock(a, m):
    assert 0 <= a < m
    return app(CLOCK, numeral(a), numeral(m))


def observe(t):
    result, _ = reduce_both(app(t, app(READ, "pair", "f", "x"), "never"))
    if result == "never":
        return None
    (tag, a), m = result
    assert tag == "pair"
    return number(a), number(m)


def build():
    return {k: fmt(v).upper() for k, v in
            dict(clock=CLOCK, meet=MEET, read=READ).items()}


def expected(x, y):
    # Independent finite oracle: enumerate one common period, never an input to SK.
    if x is None or y is None:
        return None
    (a, m), (b, n) = x, y
    period = lcm(m, n)
    hits = [t for t in range(period) if t % m == a and t % n == b]
    assert len(hits) <= 1
    return (hits[0], period) if hits else None


def audit():
    assert tuple(map(leaves, (CLOCK, GAP, MEET, READ))) == (26, 61, 2719, 96)
    terms = {None: NEVER}
    for m in range(1, 5):
        for a in range(m):
            terms[a, m] = clock(a, m)
    for x, y in product(terms, repeat=2):
        assert observe(app(MEET, terms[x], terms[y])) == expected(x, y)
    for x, y in [((1, 4), (3, 6)), ((1, 4), (2, 6)), ((2, 3), (3, 5))]:
        for u, v in [(x, y), (y, x)]:
            assert observe(app(MEET, clock(*u), clock(*v))) == expected(u, v)

    # No observation, host arithmetic or re-encoding between applications.
    samples = [((1, 2), (2, 3), (1, 4)), ((1, 2), (0, 2), (1, 3)),
               ((0, 3), (2, 3), (0, 1)), ((0, 2), (0, 3), (0, 1)),
               ((0, 1), None, (0, 3)), ((1, 2), (1, 2), (0, 1))]
    for a, b, c in samples:
        x, y, z = terms[a], terms[b], terms[c]
        target = expected(expected(a, b), c)
        assert observe(app(MEET, app(MEET, x, y), z)) == target
        assert observe(app(B, (MEET, x), (MEET, y), z)) == target
    print("121 ordered pairs, 6 larger examples, 6 triples in both forms")


if __name__ == "__main__":
    audit()
