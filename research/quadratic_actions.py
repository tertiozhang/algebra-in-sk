"""Recover the additive maps commuting with the previous SK interval step."""
from itertools import product
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, K, PLUS, app, numeral
from partitions import number, reduce_both
from rational_paths import PAIR, fraction as read_pair
from root_two import JUMP


def point(a, b):
    assert min(a, b) >= 0
    return app(PAIR, numeral(a), numeral(b))


O, E, U = point(0, 0), point(1, 0), point(0, 1)


def recover(jump):
    # For an additive step with columns (m,n),(r,m), commutation at E
    # forces n F(U) = (r b, n a) whenever F(E) = (a,b).
    m, n = read_pair((jump, E))
    r, s = read_pair((jump, U))
    if m != s or n == 0 or r % n:
        raise ValueError("Outside this coefficient construction")
    k = r // n
    row = abstract("ab", app(PAIR, app(B, numeral(k), "b"), "a"))
    return k, abstract("p", ("p", row))


FACTOR, D = recover(JUMP)
second = abstract("cd", app(PAIR, app(PLUS, "a", "c"), app(PLUS, "b", "d")))
ADD = abstract("pq", ("p", abstract("ab", ("q", second))))
# A pair supplies the image of E. Repeat addition of the two basis images.
columns = abstract("xy", app("x", (ADD, "p"), app("y", (ADD, (D, "p")), O)))
ACT = abstract("pz", ("z", columns))


def build():
    return {k: fmt(t).upper() for k, t in dict(turn=D, add=ADD, act=ACT).items()}


def check_pell():
    # Compare the orbit with an independent integer-square test at each b.
    limit = 100_000
    hits = []
    for b in range(limit+1):
        a = isqrt(2*b*b+1)
        if a*a == 2*b*b+1:
            hits.append((a, b))
    orbit = []
    a, b = 1, 0
    while b <= limit:
        orbit.append((a, b))
        a, b = 3*a+4*b, 2*a+3*b
    assert orbit == hits and len(hits) == 8
    for n, expected in enumerate(hits[:4]):
        assert read_pair(app(numeral(n), JUMP, E)) == expected
    print("Four SK powers and all eight norm-one pairs through b = 100000:", hits)


def audit():
    assert FACTOR == 2
    assert tuple(map(leaves, (D, ADD, ACT))) == (42, 91, 303)
    assert all(set(text) <= set("SK ()") for text in build().values())
    assert read_pair((D, E)) == (0, 1)
    assert read_pair(app(B, D, D, E)) == (2, 0)
    out, _ = reduce_both(app(B, D, D, E, K, "f", "x"))
    assert number(out) == 2
    assert read_pair(app(ACT, U, U)) == (2, 0)

    # Independent bounded check of the one-column criterion.
    count = 0
    for a, b, c, d in product(range(5), repeat=4):
        def f(x, y):
            return a*x+c*y, b*x+d*y

        def j(x, y):
            return 3*x+4*y, 2*x+3*y

        first = f(*j(1, 0)) == j(*f(1, 0))
        second = f(*j(0, 1)) == j(*f(0, 1))
        assert first == (c == 2*b and d == a)
        assert not first or second
        count += first
    assert count == 15

    for a, b in product(range(4), repeat=2):
        p = point(a, b)
        assert read_pair(app(B, D, D, p)) == (2*a, 2*b)
        assert read_pair(app(ACT, U, p)) == read_pair((D, p)) == (2*b, a)
        assert read_pair(app(ACT, point(3, 2), p)) == read_pair((JUMP, p))
        assert read_pair(app(ACT, p, E)) == (a, b)
        for z in (E, U):
            assert read_pair(app(B, (ACT, p), JUMP, z)) == read_pair(app(B, JUMP, (ACT, p), z))

    for a, b, c, d in product(range(3), repeat=4):
        p, q = point(a, b), point(c, d)
        expected = a*c+2*b*d, a*d+b*c
        assert read_pair(app(ADD, p, q)) == (a+c, b+d)
        assert read_pair(app(ACT, p, q)) == read_pair(app(ACT, q, p)) == expected
        assert read_pair(app(B, (ACT, p), (ACT, q), E)) == expected

    for p, q, z in product((E, U, point(1, 1)), repeat=3):
        assert read_pair(app(B, (ACT, p), (ACT, q), z)) == read_pair(app(ACT, app(ACT, p, q), z))
    print("D squared at E:", out)
    print("15 of 625 matrices, 16 actions, 81 ordered products, 27 composition triples")
    check_pell()


if __name__ == "__main__":
    audit()
