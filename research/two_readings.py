"""Recover either box projection on [0, 3*2**k) from two values."""
from collections import Counter

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, PLUS, TWO, app, layers, numeral
from number_division import DIV
from number_steps import P, ZERO
from sk_engine import reduce_both
from strong_divisibility import EQUAL
from sum_boxes import PROJECT, encode, paths, tables

THREE = numeral(3)
piece = abstract("qr", app(PLUS, app(B, "e", "r"), app(B, "d", ("f","q"))))
DIGIT = abstract("defx", app(DIV, "x", "d", piece))
same = app(DIGIT, TWO, "i", app("g", "g", "a", "b"))
other = app(DIV, "t", THREE,
            abstract("he", app(DIGIT, THREE, "e", app("g", "g", "h", "h"))))
branch = abstract("bj", app(EQUAL, "i", "j", same, other))
divide = app(DIV, "u", TWO, abstract("ai", app(DIV, "v", TWO, branch)))
choose = abstract("t", app("t", (K, divide), (K, ZERO)))
STEP = abstract("guv", (choose, app(PLUS, "u", "v")))
RECOVER = STEP, STEP
# A probe is applied to the original projection, never to a lookup table.
query = abstract("wph", app("h", ("p", (P, "w")), ("p", (P, app(B, TWO, "w")))))
ASK = abstract("np", app(query, ("n", TWO), "p"))
LEARN = abstract("np", app(ASK, "n", "p", RECOVER))


def decode(u, v, x):
    """Arithmetic implementation for the independent finite comparison."""
    if u+v == 0:
        return 0
    if u % 2 == v % 2:
        return (u%2)*(x%2) + 2*decode(u//2, v//2, x//2)
    mask, keep = divmod(u+v, 3)
    assert keep <= 1
    return keep*(x%3) + 3*decode(mask, mask, x//3)


def audit():
    for k in range(1, 8):
        w = 2**k
        n = 3*w
        rows = [tables(p)[0] for p in paths(n)]
        assert len(rows) == (k+2)*w//2
        endpoint = Counter(t[-1] for t in rows)
        assert max(endpoint.values()) == (k+1)//2
        if k >= 2:
            assert endpoint[w//2+1] == (k+1)//2
        pairs = {(t[w-1], t[2*w-1]) for t in rows}
        assert len(pairs) == len(rows)
        for t in rows:
            for x, y in enumerate(t):
                assert decode(t[w-1], t[2*w-1], x) == y
                assert decode(w-1-t[w-1], 2*w-1-t[2*w-1], x) == x-y
        if k <= 3:
            best = max(len(set(col)) for col in zip(*rows))
            assert (best == len(rows)) == (k < 3)
            print("N", n, "best single", best, "distinct pairs", len(pairs))
        print("k", k, "largest endpoint class", max(endpoint.values()))


def replay():
    costs = []
    right = K, I

    def check(term, expected):
        out, cost = reduce_both(app(term, "f", "x"), 500000)
        assert out == layers(expected)
        costs.append(cost)

    # A projection is periodic outside its interval in the implementation.
    # Check the actual query addresses separately, before using projections.
    for k in range(6):
        for selector, x in ((K,2**k-1),(right,2**(k+1)-1)):
            check(app(ASK, numeral(k), I, selector), x)

    for k in range(4):
        w = 2**k
        for path in paths(3*w):
            for selector, t in zip((K,right), tables(path)):
                p = app(PROJECT, encode(path), selector)
                # No intermediate decoding, division or path lookup by Python.
                learned = app(LEARN, numeral(k), p)
                for x in range(3*w):
                    check((learned, numeral(x)), t[x])
                if k==3 and path in ((2,2,2,3),(6,4)) and selector == K:
                    print(path, "at 7,15,23,11", [t[x] for x in (7,15,23,11)])
    print("SK observations", len(costs), "max steps", max(costs))


def build():
    return dict(learn=fmt(LEARN).upper(), recover=fmt(RECOVER).upper())


if __name__ == "__main__":
    audit()
    replay()
