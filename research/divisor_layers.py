"""Maximum subsets without a long divisibility chain. See divisor_layers.md."""
from itertools import product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, K, app, numeral
from number_order import match
from number_steps import ZERO
from partitions import number, reduce_both


# A column is a Church list. Its entries are actual card values.
NIL = ZERO
CONS = abstract("xtgz", app("g", "x", app("t", "g", "z")))
DOUBLE = B, numeral(2)
# match is the numeral 1 or 0. The K turns 1 into a left choice.
LIFT = abstract("abh", app(match("a", "b"),
    (K, app("h", "a", (DOUBLE, "b"))), app("h", "b", (DOUBLE, "a"))))
END = abstract("x", app(CONS, "x", NIL))
STEP = abstract("ygx", app(LIFT, "x", "y",
    abstract("uv", app(CONS, "u", ("g", "v")))))
PUSH = abstract("xt", app("t", STEP, END, "x"))
READ = abstract("dfxat", app("d", app("a", "f", "x"), "t"))
SHOW = app(READ, "cell", "f", "x")


def column(values):
    t = NIL
    for x in reversed(values):
        t = app(CONS, numeral(x), t)
    return t


def insertions(values, tail=NIL):
    for x in values:
        tail = app(PUSH, numeral(x), tail)
    return tail


def observe(term):
    tree, steps = reduce_both(app(term, SHOW, "nil"))
    out = []
    while tree != "nil":
        pair, tree = tree
        assert pair[0] == "cell"
        out.append(number(pair[1]))
    return tuple(out), steps

def hands(m):
    """Maximum primitive subsets of [1,m], ordered by odd part.

    Work downwards. A choice 2^a u needs an exponent strictly above
    every already chosen exponent over a proper odd multiple of u.
    """
    exps = {}
    odds = range(1, m+1, 2)

    def visit(j):
        if j < 0:
            yield tuple(u << exps[u] for u in odds)
            return
        u = odds[j]
        floor = max((1+exps[v] for v in range(3*u, m+1, 2*u)), default=0)
        for a in range(floor, (m//u).bit_length()):
            exps[u] = a
            yield from visit(j-1)

    yield from visit(len(odds)-1)


def below(a, b):
    return all(x <= y for x, y in zip(a, b, strict=True))


def cap(n, k):
    """At most k cards from each doubling column."""
    return n - (n >> k)


def border(n, m):
    # All columns with odd part greater than m have fewer than k cells.
    for u in range(m+1+(m % 2), n+1, 2):
        while u <= n:
            yield u
            u *= 2


def stack(n, layers):
    m = n >> (len(layers)-1)
    result = list(border(n, m))
    for j, row in enumerate(layers):
        result.extend(x << j for x in row)
    return tuple(sorted(result))


def maximum(n, k):
    """Generate each optimum once. No search through subsets of [1,n]."""
    if n < 1 or k < 1:
        raise ValueError("Use positive n and k")
    if k >= n.bit_length():
        yield tuple(range(1, n+1))
        return
    rows = sorted(hands(n >> (k-1)))
    path = []

    def visit(start):
        if len(path) == k:
            yield stack(n, path)
            return
        for i in range(start, len(rows)):
            if not path or below(path[-1], rows[i]):
                path.append(rows[i])
                yield from visit(i)
                path.pop()

    yield from visit(0)


def coefficients(m):
    """Count strict chains by length, then stretch each into k layers."""
    rows = sorted(hands(m))
    prior = [[j for j in range(i) if below(rows[j], b)]
             for i, b in enumerate(rows)]
    weights = [1]*len(rows)
    counts = []
    while any(weights):
        counts.append(sum(weights))
        weights = [sum(weights[j] for j in row) for row in prior]
    return tuple(counts)


def count(coeff, k):
    return sum(c * comb(k-1, i) for i, c in enumerate(coeff))


def direct(n):
    """Independent audit. Extend every subset by its largest card."""
    best = [set() for _ in range(n.bit_length()+1)]
    sizes = [-1]*len(best)
    lengths = {}

    def visit(start, height):
        size = len(lengths)
        if size >= sizes[height]:
            if size > sizes[height]:
                best[height].clear()
                sizes[height] = size
            best[height].add(tuple(lengths))
        for x in range(start, n+1):
            lengths[x] = 1+max((d for y, d in lengths.items() if x % y == 0), default=0)
            visit(x+1, max(height, lengths[x]))
            del lengths[x]

    visit(1, 0)
    # Maximum size strictly increases up to the full height (verified here).
    assert all(a < b for a, b in zip(sizes, sizes[1:]))
    return best


def audit(limit):
    checked = outputs = 0
    for n in range(1, limit+1):
        for k, expected in enumerate(direct(n)[1:], 1):
            generated = list(maximum(n, k))
            assert len(generated) == len(expected) and set(generated) == expected, (n, k)
            assert all(len(row) == cap(n, k) for row in expected)
            assert count(coefficients(n >> (k-1)), k) == len(expected)
            outputs += len(expected)
        checked += 1 << n
    return checked, outputs

def build():
    return dict(hands=sorted(hands(8)), push=fmt(PUSH).upper(), read=fmt(READ).upper())


def verify_lesson():
    a, b = numeral(3), numeral(6)
    pair = app("h", a, (DOUBLE, b))
    for x, y in [(a, b), (b, a)]:
        assert reduce_both(app(LIFT, x, y, "h"))[0] == reduce_both(pair)[0]
    # Intermediate lines in the book denote equality of normal forms.
    # Normal order can postpone reduction of (Nil Step End) past this point.
    lines = [app(PUSH, a, app(CONS, b, NIL)), app(STEP, b, END, a),
             app(LIFT, a, b, abstract("uv", app(CONS, "u", (END, "v")))),
             app(CONS, a, (END, (DOUBLE, b)))]
    expected = reduce_both(lines[0])[0]
    assert all(reduce_both(t)[0] == expected for t in lines)
    assert observe(lines[0])[0] == (3, 12)
    assert observe(insertions((2, 8, 4)))[0] == (2, 8, 32)


def verify_sk():
    # These tails need not be increasing, normalized or from a legal deck.
    trials = 0
    for items in [(), (3,), (5, 2), (2, 2, 1)]:
        tail = column(items)
        for a, b in product(range(1, 5), repeat=2):
            left = observe(insertions((a, b), tail))[0]
            right = observe(insertions((b, a), tail))[0]
            assert left == right
            trials += 1

    rows = build()["hands"]
    cache = {}
    for k in range(1, 4):
        n = 8 << (k-1)
        seen = set()
        for group in product(rows, repeat=k):
            cards = list(border(n, 8))
            for values in zip(*group, strict=True):
                if values not in cache:
                    # No decoding or re-encoding between two calls to PUSH.
                    result, cost = observe(insertions(values))
                    assert result == tuple(x << j for j, x in enumerate(sorted(values)))
                    cache[values] = result
                cards.extend(cache[values])
            seen.add(tuple(sorted(cards)))
        assert seen == set(maximum(n, k))
        print("SK rows", k, "ordered inputs", len(rows)**k, "distinct decks", len(seen))
    assert observe(insertions((4, 8)))[0] == (4, 16)
    assert observe(insertions((6, 3)))[0] == (3, 12)
    print("commuting pairs", trials, "distinct columns", len(cache), "Push leaves", leaves(PUSH))


def verify_counts():
    c = coefficients(8)
    assert c == (5, 9, 7, 2)
    for k in range(1, 101):
        assert count(c, k) == (k+1)*(k+2)*(2*k+3)//6
    for m in range(1, 21):
        c = coefficients(m)
        for k in range(1, 5):
            n = m << (k-1)
            assert sum(1 for _ in maximum(n, k)) == count(c, k)
    coeff = coefficients(40)
    assert count(coeff, 2) == sum(1 for _ in maximum(80, 2)) == 8748
    assert count(coeff, 10) == 1493733384
    print("M=40 strict chains", coeff, "k=10 decks", count(coeff, 10))


if __name__ == "__main__":
    print("direct subsets and optima", audit(20))
    verify_counts()
    verify_lesson()
    verify_sk()
