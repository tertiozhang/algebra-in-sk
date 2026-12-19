"""Minimal observable states and one-hole contexts of rooted prime trees."""
from collections import Counter
from functools import lru_cache
from itertools import product

from analyze import fmt
from clock_bit import abstract
from edge_bound import coefficient, graph
from natural_numbers import app
from sk_engine import reduce_both


def attach(x, y):
    a, b = x
    c, d = y
    return a*(d-c), -b*c


def score(s):
    return s[0]-s[1]


# "." is a singleton vertex. (x,y) hangs y from the root of x.
# "?" is one input tree reused across all seven probes of a context.
def cost(t):
    return cost(t[0])+cost(t[1]) if isinstance(t, tuple) else int(t == ".")


def shortest(seed, generate):
    # Every improvement has a positive integral cost decrease.
    best = dict(seed)
    while True:
        changed = False
        for value, term in generate(list(best.items())):
            if value not in best or cost(term) < cost(best[value]):
                best[value] = term
                changed = True
        if not changed:
            return best


def grow(items):
    for (a, x), (b, y) in product(items, repeat=2):
        yield attach(a, b), (x, y)


TREES = shortest({(1, 1): "."}, grow)
STATES = ((1, 1), (0, -1), (-1, 0), (-1, -1), (0, 1), (1, 0), (0, 0))
assert set(TREES) == set(STATES)


def extend(items):
    for (f, t), (a, x) in product(items, TREES.items()):
        yield tuple(attach(b, a) for b in f), (t, x)
        yield tuple(attach(a, b) for b in f), (x, t)


CONTEXTS = shortest({STATES: "?"}, extend)
LABELS = "abcdefg"
TAGS = [abstract(LABELS, name) for name in LABELS]
TABLE = [[STATES.index(attach(x, y)) for y in STATES] for x in STATES]
ROWS = [TAGS[row[0]] if len(set(row)) == 1 else app("y", *(TAGS[i] for i in row))
        for row in TABLE]
GRAFT = abstract("xy", app("x", *ROWS))
READ = abstract("xzpm", app("x", *({0: "z", 1: "p", -1: "m"}[score(t)] for t in STATES)))


def fold(t, tip, graft, hole=None):
    if t == ".":
        return tip
    if t == "?":
        return hole
    return graft(*(fold(s, tip, graft, hole) for s in t))


def as_sk(t, hole=None):
    return fold(t, TAGS[0], lambda a, b: app(GRAFT, a, b), hole)


def terms():
    return dict(tip=fmt(TAGS[0]).upper(), graft=fmt(GRAFT).upper(),
                read=fmt(READ).upper())


def shape(t):
    # Each left subtree keeps its root at vertex zero.
    def combine(left, right):
        n, edges = left
        m, more = right
        return n+m, edges+[(0, n)]+[(i+n, j+n) for i, j in more]
    return fold(t, (1, []), combine)


@lru_cache(None)
def trees(n):
    if n == 1:
        return (".",)
    return tuple((x, y) for i in range(1, n)
                 for x in trees(i) for y in trees(n-i))


def holes(t):
    if t == ".":
        yield "?"
    else:
        x, y = t
        for sub in holes(x):
            yield (sub, y)
        for sub in holes(y):
            yield (x, sub)


def observe(t):
    markers = ["tag"+label for label in LABELS]
    out, _ = reduce_both(app(t, *markers), 50000)
    return STATES[markers.index(out)]


def verify():
    assert len(CONTEXTS) == 25
    assert len({(score(x), score(attach(STATES[0], x))) for x in STATES}) == 7
    assert Counter(len(set(f)) for f in CONTEXTS) == {1: 1, 3: 18, 7: 6}
    print("minimal vertices", [cost(TREES[x]) for x in STATES])
    print("added vertices", sorted(Counter(map(cost, CONTEXTS.values())).items()))
    for a, b in product(range(7), repeat=2):
        term = app(GRAFT, TAGS[a], TAGS[b])
        assert reduce_both(term, 50000)[0] == TAGS[TABLE[a][b]]
    assert reduce_both(app(GRAFT, TAGS[6], "unfilled"), 50000)[0] == TAGS[6]
    for f, t in CONTEXTS.items():
        for x, y in zip(STATES, f):
            assert observe(as_sk(t, as_sk(TREES[x]))) == y

    first, contexts = {}, {}
    for n in range(1, 9):
        for t in trees(n):
            state = fold(t, STATES[0], attach)
            first.setdefault(state, n)
            size, edges = shape(t)
            assert size == n and score(state) == coefficient(graph(n, edges))
            assert observe(as_sk(t)) == state
            ans = reduce_both(app(READ, as_sk(t), "zero", "plus", "minus"), 50000)[0]
            assert ans == ("zero", "plus", "minus")[score(state)]
            if n <= 7:
                for h in holes(t):
                    f = tuple(fold(h, STATES[0], attach, x) for x in STATES)
                    contexts.setdefault(f, n-1)
    assert first == {x: cost(t) for x, t in TREES.items()}
    assert contexts == {f: cost(t) for f, t in CONTEXTS.items()}
    print("trees", sum(len(trees(n)) for n in range(1, 9)))
    print("contexts", sum(n*len(trees(n)) for n in range(1, 8)))


if __name__ == "__main__":
    verify()
