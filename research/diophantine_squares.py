"""Two coordinates for the same equation, with one closed SK search operator."""
from itertools import product
from math import isqrt

from analyze import fmt, next_sk
from book_replay import A as OTHER_ADD
from check_synthesis import upper
from clock_bit import abstract, leaves
from natural_numbers import B, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from transfer.terms import step


def square(t):
    return app(B, t, t)


def branch(x, y, lt, eq, gt):
    return choose(V6, x, y, lt, eq, gt)


def gap(add):
    return abstract("uvh", app("h", "v", app(add, "u", "v")))


XY = abstract("uvh", app("h", "u", "v"))
GAP = gap(PLUS)
ALT = gap(OTHER_ADD)
HIT = abstract("xyab", app("a", "x", "y"))
MISS = abstract("ab", "b")
NORM = abstract("xy", app(PLUS, square("x"), square("y")))


def score(u, v):
    return app("d", u, v, NORM)


def answer(u, v):
    return app("d", u, v, HIT)


# Rows and columns are strictly increasing for both coordinate systems.
down = app("r", "r", "d", "n", "u", (P, "v"))
across = app("r", "r", "d", "n", (NEXT, "u"), "v")
SCAN = abstract("rdnuv", branch(score("u", "v"), "n", across, answer("u", "v"),
                                 branch("v", ZERO, MISS, MISS, down)))
# The domain is nonnegative. Grow the upper edge until it reaches the target.
GROW = abstract("rdnv", branch(score(ZERO, "v"), "n",
                               app("r", "r", "d", "n", (NEXT, "v")),
                               answer(ZERO, "v"),
                               app(SCAN, SCAN, "d", "n", ZERO, (P, "v"))))
SEARCH = abstract("dn", app(GROW, GROW, "d", "n", ZERO))
READ = abstract("xy", app("p", app("x", "f", "a"), app("y", "g", "b")))
DECODERS = (XY, GAP, ALT)
DISPLAY = (0, 2, 3, 7, 13, 25, 50, 65)


def count(t, mark, end):
    n = 0
    while isinstance(t, tuple) and t[0] == mark:
        n += 1
        t = t[1]
    assert t == end
    return n


def solve(n, decoder, limit=250000):
    return observe(app(SEARCH, decoder, numeral(n), READ, "m"), limit)


def observe(t, limit=250000):
    # Only spectator tokens p, f, g, a, b, m are free in this observation.
    # Neither reducer receives a list of candidates or a proposed answer.
    other = upper(t)
    for steps in range(limit+1):
        u = next(next_sk(t), None)
        v = step(other)
        if u is None:
            assert v is None and upper(t) == other
            if t == "m":
                return None, steps
            assert t[0][0] == "p"
            return (count(t[0][1], "f", "a"), count(t[1], "g", "b")), steps
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: SK reduction budget exhausted")


def reference(n):
    # Bounded arithmetic is an independent test oracle only.
    return [(x, y) for x, y in product(range(isqrt(n)+1), repeat=2)
            if x <= y and x*x+y*y == n]


def check(n):
    runs = [solve(n, d) for d in DECODERS]
    pairs = reference(n)
    first = min(pairs, default=None)
    close = min(pairs, key=lambda p: p[1]-p[0], default=None)
    assert [p for p, _ in runs] == [first, close, close]
    return runs


def build():
    def sk(t):
        leaves(t)  # Reject any variable left in a program before serializing.
        return fmt(t).upper()
    return dict(search=sk(SEARCH), decoders=list(map(sk, DECODERS)), observer=upper(READ), inputs=DISPLAY,
                samples={str(n): check(n) for n in DISPLAY})


def audit():
    assert [leaves(t) for t in (SEARCH, XY, GAP, ALT, NORM)] == [2570, 19, 31, 86, 39]
    try:
        solve(7, XY, 10)
    except RuntimeError as exc:
        assert "Unknown" in str(exc)
    else:
        raise AssertionError("A timeout cannot mean no solution")

    rows = [check(n) for n in range(66)]
    assert rows[50] == [((1, 7), 14706), ((5, 5), 5477), ((5, 5), 6670)]
    assert rows[65] == [((1, 8), 18958), ((4, 7), 31346), ((4, 7), 35089)]
    print("solver and decoder leaves", [leaves(t) for t in (SEARCH, *DECODERS)])
    for n in DISPLAY:
        print(n, rows[n])
    print("distinct first solutions", [n for n, (a, b, _) in enumerate(rows) if a[0] != b[0]])
    print("no solution", sum(a[0] is None for a, _, _ in rows))
    print("direct / gap wins", sum(a[1] < b[1] for a, b, _ in rows),
          sum(a[1] > b[1] for a, b, _ in rows))


if __name__ == "__main__":
    audit()
