"""Euclid and Bézout from two Church numerals. The order of the handlers carries the sign."""
from math import gcd

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, PLUS, app, numeral
from number_division import DIV
from number_steps import ZERO
from transfer.terms import step

# For a = qb + r, replace u b - v r by (u + q v) b - v a.
LIFT = abstract("qhduv", app("h", "d", "v", app(PLUS, "u", app(B, "q", "v"))))
PASS = abstract("cjlqr", app("c", "r", app(LIFT, "q", "l"), app(LIFT, "q", "j")))
more = app(DIV, "a", "b", app(PASS, app("g", "g", "b"), "j", "l"))
LOOP = abstract("gabjl", app("b", (K, more), app("j", "a", I, ZERO)))
EUCLID = LOOP, LOOP
EXAMPLES = ((8, 5), (12, 8), (5, 8), (15, 6), (9, 3), (0, 7), (7, 0), (0, 0))


# Scale a certificate if and only if the target divides evenly by d.
SCALE = abstract("hzduvqr", app("r", (K, "z"),
                              app("h", "d", app(B, "q", "u"), app(B, "q", "v"))))
positive = app(DIV, "c", "d", app(SCALE, "h", "z", "d", "u", "v"))
both_zero = app("c", (K, "z"), app("h", ZERO, ZERO, ZERO))
FINISH = abstract("chzduv", app("d", (K, positive), both_zero))
SOLVE = abstract("abcjlz", app(EUCLID, "a", "b", app(FINISH, "c", "j", "z"),
                               app(FINISH, "c", "l", "z")))
READ = abstract("tfxduv", app("t", *(app(t, "f", "x") for t in "duv")))


def handler(tag):
    return app(READ, tag, "f", "x")


def decode(t):
    n = 0
    while isinstance(t, tuple) and t[0] == "f":
        n += 1
        t = t[1]
    assert t == "x"
    return n


def compute(a, b, c=None, budget=250000):
    args = (numeral(a), numeral(b))
    readers = handler("pos"), handler("neg")
    t = (app(EUCLID, *args, *readers) if c is None else
         app(SOLVE, *args, numeral(c), *readers, "miss"))
    other = upper(t)
    for i in range(budget+1):
        x, y = next(next_sk(t), None), step(other)
        if x is None:
            assert y is None and upper(t) == other
            if t == "miss":
                d = gcd(a, b)
                assert c is not None and (c % d if d else c)
                return None, i
            ((tag, d), u), v = t
            assert tag in ("pos", "neg")
            d, u, v = map(decode, (d, u, v))
            sign = 1 if tag == "pos" else -1
            assert d == gcd(a, b) and sign*(a*u-b*v) == (d if c is None else c)
            return (d, sign*u, -sign*v), i
        assert y is not None
        t, other = x, y
    raise RuntimeError("Unknown: Euclidean reduction budget exhausted")


def build():
    return dict(limit=15, euclid=fmt(EUCLID).upper(), solve=fmt(SOLVE).upper(),
                reader=fmt(READ).upper())


def audit():
    assert (leaves(EUCLID), leaves(SOLVE)) == (874, 1832)
    # Check the divisibility certificate, not just equality with a library gcd.
    total = 0
    for a in range(16):
        for b in range(16):
            (d, u, v), _ = compute(a, b)
            assert (a % d == b % d == 0) if d else a == b == 0
            for c in range(9) if max(a, b) <= 8 else (1,):
                answer, _ = compute(a, b, c)
                if d == 0:
                    assert answer == (None if c else (0, 0, 0))
                elif c % d:
                    assert answer is None
                else:
                    q = c // d
                    assert answer == (d, q*u, q*v)
                total += 1
    assert total == 904
    assert compute(8, 5, 31)[0] == (1, 62, -93)
    assert compute(12, 8, 6)[0] is None
    assert compute(12, 8, 4)[0] == (4, 1, -1)
    print("256 certificates,", total + 3, "integer equations checked")


if __name__ == "__main__":
    audit()
    for a, b in EXAMPLES:
        print(a, b, compute(a, b))
