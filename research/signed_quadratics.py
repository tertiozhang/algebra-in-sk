"""Take differences before or after adjoining sqrt(2). Compare all four counts."""
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, PLUS, app, numeral
from number_steps import P
from quadratic_actions import ACT, ADD, PAIR, point, read_pair
from root_two import BOTH, JUMP
from partitions import number, reduce_both


# (x + y T)(u + v T) with w acting on the coefficient of T^2.
xu, yv = app("m", "x", "u"), app("m", "y", "v")
xv, yu = app("m", "x", "v"), app("m", "y", "u")
outputs = app(PAIR, app("a", xu, ("w", yv)), app("a", xv, yu))
MIX = abstract("wampq", ("p", abstract("xy", ("q", abstract("uv", outputs)))))
NEG = abstract("p", ("p", abstract("ab", app(PAIR, "b", "a"))))
TRIM = abstract("p", ("p", abstract("ab", app(PAIR, app("b", P, "a"), app("a", P, "b")))))
DOUBLE = abstract("p", app(ADD, "p", "p"))
Z_MUL = app(MIX, I, PLUS, B)
SIGNED_FIRST = app(MIX, DOUBLE, ADD, Z_MUL)
ROOT_FIRST = app(MIX, I, ADD, ACT)

flip = app(PAIR, app(PAIR, "c", "e"), app(PAIR, "d", "f"))
FLIP = abstract("p", ("p", abstract("ab", ("a", abstract("cd", ("b", abstract("ef", flip)))))))
CLEAN = abstract("p", ("p", abstract("ab", app(PAIR, (TRIM, "a"), (TRIM, "b")))))


def build():
    return {k: fmt(t).upper() for k, t in
            dict(mix=MIX, neg=NEG, trim=TRIM, double=DOUBLE, flip=FLIP, clean=CLEAN).items()}


def raw(a, b, c, d):
    return app(PAIR, point(a, b), point(c, d))


def signed(a, b):
    return raw(max(a, 0), max(-a, 0), max(b, 0), max(-b, 0))


def read(t):
    ((tag, x), y), _ = reduce_both((t, app(BOTH, "out", "pair", "f", "x")))
    assert tag == "out"

    def unpack(v):
        ((kind, a), b) = v
        assert kind == "pair"
        return number(a), number(b)

    return unpack(x) + unpack(y)


def routes(p, q):
    first = app(SIGNED_FIRST, p, q)
    second = (FLIP, app(ROOT_FIRST, (FLIP, p), (FLIP, q)))
    return first, second


def canonical(x, y):
    return max(x, 0), max(-x, 0), max(y, 0), max(-y, 0)


def audit():
    for a, b in product(range(4), repeat=2):
        p = point(a, b)
        assert read_pair((NEG, p)) == (b, a)
        assert read_pair((TRIM, p)) == canonical(a-b, 0)[:2]
        for c, d in product(range(4), repeat=2):
            q = point(c, d)
            assert read_pair(app(ADD, p, q)) == (a+c, b+d)
            assert read_pair(app(Z_MUL, p, q)) == (a*c+b*d, a*d+b*c)

    for a, b, c, d in product(range(2), repeat=4):
        p = raw(a, b, c, d)
        assert read((FLIP, (FLIP, p))) == (a, b, c, d)
        for e, f, g, h in product(range(2), repeat=4):
            left, right = routes(p, raw(e, f, g, h))
            assert read(left) == read(right)
            x, y, u, v = a-b, c-d, e-f, g-h
            assert read((CLEAN, left)) == canonical(x*u+2*y*v, x*v+y*u)

    # Clean expects differences inside, not the two coordinates of a quadratic.
    u, v, x, y = signed(1, 1), signed(-1, 1), signed(3, 1), signed(1, 2)
    assert read((CLEAN, (FLIP, u))) == (0, 0, 0, 0)
    assert read((FLIP, (CLEAN, u))) == (1, 1, 0, 0)
    for p, q, expected in [
            (u, v, (1, 0)), (y, v, (3, -1)), (x, signed(3, -1), (7, 0)),
            (signed(3, 2), signed(3, -2), (1, 0)), (x, y, (7, 7))]:
        left, right = routes(p, q)
        assert read(left) == read(right)
        assert read((CLEAN, left)) == canonical(*expected)
        print(read(left), "=>", expected)
    assert read((CLEAN, app(SIGNED_FIRST, x, app(SIGNED_FIRST, y, v)))) == (7, 0, 0, 0)

    lift = abstract("gp", ("p", abstract("ab", app(PAIR, ("g", "a"), ("g", "b")))))
    for a, b in [(0, 0), (1, 0), (0, 1), (1, -1), (-1, 1)]:
        p = signed(a, b)
        forward = (FLIP, app(lift, JUMP, (FLIP, p)))
        assert read(forward) == read(app(SIGNED_FIRST, signed(3, 2), p))
        back = app(SIGNED_FIRST, signed(3, -2), forward)
        assert read((CLEAN, back)) == canonical(a, b)
    print("256 integer products, 256 four-count products, 5 inverse steps")
    print("S/K leaves:", [leaves(t) for t in (MIX, NEG, TRIM, DOUBLE, FLIP, CLEAN,
                                                Z_MUL, SIGNED_FIRST, ROOT_FIRST)])


if __name__ == "__main__":
    audit()
