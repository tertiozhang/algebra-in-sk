"""Which square rules preserve associativity on the free group F(A,B)?"""
from itertools import product

from analyze import fmt
from clock_bit import I, abstract, app, leaves
from observable_states import normalize
from quadratic_words import LETTERS, decode, reduce_free, word, words


# Fold each letter into the continuation on its right, using the inverse letter.
REV = abstract("fhx", ("h", ("f", "x")))
INV = abstract("uABab", app("u", *((REV, c) for c in "abAB"), I))
SUB = abstract("uvwABab", app("u", app("v", *LETTERS), app("w", *LETTERS),
                              app(INV, "v", *LETTERS), app(INV, "w", *LETTERS)))
MUL = abstract("ruv", app(SUB, "u", "v", app(SUB, "v", word("B"), "r")))


def inverse(s):
    return s[::-1].swapcase()


def replace(s, x, y):
    images = dict(zip(LETTERS, (x, y, inverse(x), inverse(y))))
    return "".join(images[c] for c in s)


def mul(r, u, v):
    return replace(u, v, replace(v, "B", r))


def sides(r, w):
    return mul(r, r, w), mul(r, "B", mul(r, "B", w))


def check_sk(r, w):
    op = (MUL, word(r))
    b, z = word("B"), word(w)
    left = decode(app(op, app(op, b, b), z))
    right = decode(app(op, b, app(op, b, z)))
    assert (left, right) == sides(r, w)
    return [left, right, reduce_free(left), reduce_free(right)]

def reduced(n):
    """Grow only reduced words, avoiding all branches with an inverse pair."""
    layer = [""]
    yield from layer
    for _ in range(n):
        layer = [s+c for s in layer for c in LETTERS if not s.endswith(c.swapcase())]
        yield from layer


def passes(r, w):
    l, h = sides(r, w)
    return reduce_free(l) == reduce_free(h)


def classify(r):
    s = reduce_free(r)
    return s == "A" or set(s) <= {"B", "b"}


def build():
    assert normalize(app(REV, "f", "h", "x")) == ("h", ("f", "x"))
    for s in words(2):
        assert decode((INV, word(s))) == inverse(s)
    rows = []
    for r in reduced(2):
        probes = [check_sk(r, w) for w in ("AA", "AB")]
        assert all(l == h for _, _, l, h in probes) == classify(r)
        rows.append(dict(rule=r, probes=probes, accepted=classify(r)))
    ops = dict(Inv=INV, Sub=SUB, Mul=MUL)
    return dict(rows=rows, terms={k: fmt(t).upper() for k, t in ops.items()},
                sizes={k: leaves(t) for k, t in ops.items()})


def audit():
    pool = list(reduced(8))
    first = [r for r in pool if passes(r, "AA")]
    keep = [r for r in first if passes(r, "AB")]
    assert keep == [r for r in pool if classify(r)]
    assert (len(pool), len(first), len(keep)) == (13121, 33, 18)
    assert passes("a", "AA") and not passes("a", "AB")
    assert not passes("AB", "AA") and passes("AB", "AB")
    print("Reduced rules up to length 8, after AA, after AB:", len(pool), len(first), len(keep))

    # Independent control on all triples in a small ball, without truncating products.
    small = list(reduced(2))
    for r in small:
        def times(u, v):
            return reduce_free(mul(r, u, v))

        failures = 0
        for u, v, w in product(small, repeat=3):
            failures += times(times(u, v), w) != times(u, times(v, w))
        assert (failures == 0) == classify(r)
        if classify(r) and r != "A":
            # B -> b identifies the n and -n rules only in the cyclic-image family.
            def flip(s):
                return replace(s, "A", "b")
            for u, v in product(small, repeat=2):
                assert flip(times(u, v)) == reduce_free(mul(inverse(r), flip(u), flip(v)))
        if r == "A":
            assert replace(times("B", "AB"), "A", "b") == "bA"
            assert times("b", "Ab") == "Ab"
        if classify(r):
            def distributes(u):
                return all(times(u, x+y) == reduce_free(times(u, x) + times(u, y))
                           for x, y in product(small, repeat=2))
            expected = {"", "A", "B"} if r == "A" else {s for s in small if classify(s)}
            assert {u for u in small if distributes(u)} == expected
    print(len(small)**4, "bounded associativity checks")
    for r in ("A", "a", "AB", "BB", "bb", ""):
        for u, v in product(words(1), words(2)):
            assert decode(app(MUL, word(r), word(u), word(v))) == mul(r, u, v)


if __name__ == "__main__":
    audit()
    print(build()["sizes"])
