"""Compile observations of the larger coordinate without constructing 2**k times it."""
from collections import Counter
from itertools import product
from math import gcd

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from diophantine_squares import SEARCH, XY, reference
from natural_numbers import I, K, NEXT, app, numeral
from number_divisibility import repeat
from number_remainder import send, wrap
from square_guard import PAIR, packed
from transfer.terms import step


def count_by_merging(m, depth, period=1):
    """Require P(2^depth z) = P(2^(depth+period) z) for every residue."""
    assert m > 0 and depth >= 0 and period > 0
    parent = list(range(m))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(0, m, gcd(m, 2**depth)):
        parent[root(i)] = root(i * pow(2, period, m) % m)
    return 2 ** len({root(i) for i in range(m)})


def profile(bits):
    """Least preperiod and period of the whole sequence of pulled-back questions."""
    seen = {}
    while bits not in seen:
        seen[bits] = len(seen)
        bits = tuple(bits[2*i % len(bits)] for i in range(len(bits)))
    return seen[bits], len(seen) - seen[bits]


TRUE, FALSE = K, (K, I)
SEED = abstract("b", ("b", K))
MOVE = abstract("gb", ("b", abstract("an", ("n", "g"))))
NODE = abstract("anh", app("h", "a", "n"))
SLOT = wrap(11, I)
INDEX = abstract("y", app("y", send(SLOT), SLOT))
ASK = abstract("tjp", ("p", abstract("cv", app("j", "c",
    abstract("xy", app("t", (INDEX, "y"), "v")), FALSE))))


def cell(a, rest):
    return app(NODE, a, send(rest))


def reader(bits):
    """Compile a,b,c,d,c,d,... for one residue. A flat tail discards the iterator."""
    a, b, c, d = [TRUE if digit else FALSE for digit in bits]
    if c != d:
        loop = abstract("t", cell(c, cell(d, ("t", "t"))))
        row = cell(a, cell(b, (loop, loop)))
    elif b != c:
        row = cell(a, app(NODE, b, (K, c)))
    elif a != b:
        row = app(NODE, a, (K, b))
    else:
        return K, a
    return abstract("v", app("v", MOVE, SEED, row))


WORDS = tuple(product(range(2), repeat=4))
READERS = {bits: reader(bits) for bits in WORDS}


def table(bits):
    assert len(bits) == 12

    def option(r):
        word = tuple(bits[(r << i) % 12] for i in range(4))
        return wrap(r, READERS[word])

    return abstract("h", app("h", *(option(r) for r in reversed(range(12)))))


def run(t, limit=250000):
    t = app(t, "yes", "no")
    other = upper(t)
    for n in range(limit + 1):
        u = next(next_sk(t), None)
        v = step(other)
        if u is None:
            assert v is None and t == other and t in ("yes", "no")
            return t == "yes", n
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: observation budget exhausted")


def query(bits, p):
    return run(app(ASK, table(bits), (SEARCH, XY), p))


PRESETS = ((0, 3, 6, 9), (0, 2, 4, 6, 8, 10), (0, 4, 8), (1, 4, 7, 10))


def build():
    def sk(term):
        leaves(term)
        return fmt(term).upper()

    return dict(ask=sk(ASK), readers=[sk(READERS[w]) for w in WORDS], presets=PRESETS,
                counts=[count_by_merging(12, d) for d in range(3)])


def audit():
    # Independent check of the graph constraints. Only small moduli enumerate predicates.
    for m in range(1, 13):
        hist = Counter(profile(p) for p in product(range(2), repeat=m))
        for depth in range(4):
            for period in range(1, 6):
                assert count_by_merging(m, depth, period) == sum(
                    n for (r, p), n in hist.items() if r <= depth and period % p == 0)
    assert hist == {(r, p): n for r, n in enumerate((4, 252, 1792)) for p in (1, 2)}
    assert [count_by_merging(60, r) for r in range(3)] == [2**5, 2**35, 2**50]
    print("mod 12 (preperiod, period)", sorted(hist.items()))
    print("mod 60 bounded counts", [count_by_merging(60, r) for r in range(3)])
    delta = abstract("x", ("x", "x"))
    omega = delta, delta
    for (a, b, c, d), program in READERS.items():
        for k in range(13):
            bit = (a, b, c, d)[k if k < 2 else 2 + k % 2]
            assert run((program, numeral(k)))[0] == bit
        if c == d:
            depth = 2 if b != c else int(a != b)
            for z in ("hole", omega):
                assert run((program, repeat(NEXT, depth, z))) == run((program, numeral(9)))
    for r in range(12):
        test = table(tuple(int(i == r) for i in range(12)))
        for y in range(24):
            assert run(app(test, (INDEX, numeral(y)), numeral(0)))[0] == (y % 12 == r)
    for residues in PRESETS:
        bits = tuple(int(i in residues) for i in range(12))
        for c in (0, 3, 9, 50):
            pairs = reference(c)
            for k in range(7):
                value, cost = query(bits, packed(c, k))
                assert value == bool(pairs and pairs[0][1] * 2**k % 12 in residues)
                if k < 3:
                    full = reference(c * 4**k)
                    assert value == bool(full and full[0][1] % 12 in residues)
        print("base 50", residues, [query(bits, packed(50, k)) for k in (0, 1, 2, 4, 6)])
        for c in (3, 9, 50):
            if c == 3 or (c == 9 and residues == PRESETS[-1]) or residues == PRESETS[0]:
                assert query(bits, app(PAIR, numeral(c), omega)) == query(bits, packed(c, 0))
        assert query(bits, packed(50, 4))[0] == query(bits, packed(200, 3))[0]
    print("16 readers, 288 residue selections, 112 full queries plus redundant inputs")


if __name__ == "__main__":
    audit()
    build()
