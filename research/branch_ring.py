"""Full-LCM coefficients for a ring of rooted prime trees."""
from collections import Counter
from itertools import product
from math import lcm

from analyze import fmt
from clock_bit import abstract
from edge_bound import DOWN, HOME, SLOTS, UP, coefficient, graph
from natural_numbers import app
from overlap_weight import merged
from sk_engine import reduce_both
from stream_integers import NEG
from tree_states import (CONTEXTS, GRAFT, STATES, TAGS, TREES, attach, shape)

LETTERS = "ABCDEFG"
PLUS, MINUS = ("p", "x"), ("d", "x")
FIRST = abstract("tpdx", app("t", PLUS, "x", MINUS, MINUS, "x", PLUS, "x"))
SECOND = abstract("tpdx", app("t", PLUS, MINUS, "x", MINUS, PLUS, "x", "x"))
SUB = abstract("uvpdx", app("u", "p", "d", app("v", "d", "p", "x")))
CLOSE = abstract("h", app(SUB, (NEG, (FIRST, ("h", TAGS[5]))),
                          (SECOND, ("h", TAGS[4]))))
DIAL = abstract("w", app("w", UP, DOWN, HOME))
COMPOSE = abstract("uvx", ("u", ("v", "x")))


def terms():
    return dict(close=fmt(CLOSE).upper(), compose=fmt(COMPOSE).upper(),
                dial=fmt(DIAL).upper(),
                tags=[fmt(t).upper() for t in TAGS])


def segment(word):
    out = STATES
    for letter in reversed(word):
        t = STATES[LETTERS.index(letter)]
        out = tuple(attach(t, u) for u in out)
    return out


def close(f):
    return -f[5][0]-f[4][1]


def replay(word):
    # Compile a function, then supply the function itself to CLOSE.
    def step(ch):
        return GRAFT, TAGS[LETTERS.index(ch)]
    h = step(word[-1])
    for ch in reversed(word[:-1]):
        h = app(COMPOSE, step(ch), h)
    markers = ["slot"+c for c in SLOTS]
    result, steps = reduce_both(app(DIAL, (CLOSE, h), *markers), 50000)
    i = markers.index(result)
    return (i if i < 5 else i-9), steps


def expand(word):
    n, edges, roots = 0, [], []
    for ch in word:
        size, local = shape(TREES[STATES[LETTERS.index(ch)]])
        roots.append(n)
        edges.extend((i+n, j+n) for i, j in local)
        n += size
    edges.extend(zip(roots, roots[1:]+roots[:1]))
    return graph(n, edges)


def counts(n):
    # Trace of the three-direction walk, corrected for the all-A word.
    assert n >= 3
    a, b, c = 3, 1, 5
    for _ in range(3, n+1):
        a, b, c = b, c, c+2*b+4*a
    double = int(n % 3 == 0)
    live = (c+1-3*double)*2**n
    return {0: 7**n-live, 1: live-double*2**n, 2: double*2**n}


def verify():
    for factor, expected in ((65, 1), (39, 0)):
        rules = [6, 15, 35, 14, 22, factor, 221]
        assert merged(rules).get(lcm(*rules), 0) == expected

    # Discover representatives by closure under extension, without a size cap.
    reps = {STATES: ""}
    queue = [""]
    for w in queue:
        for ch in LETTERS:
            v = segment(w+ch)
            if v not in reps:
                reps[v] = w+ch
                queue.append(w+ch)
    assert set(reps) == set(CONTEXTS)
    # Identity padding also turns short strings into legal rings.
    probes = ("AAA", "AAAA", "AAAB", "AAAAB")
    signatures = {tuple(close(segment(w+p)) for p in probes) for w in queue}
    assert len(signatures) == 25
    assert all(len({v[i] for v in reps}) < 25 for i in range(7))

    hist = {STATES: 1}
    peak = checks = 0
    for n in range(1, 31):
        nxt = Counter()
        for v, weight in hist.items():
            for t in STATES:
                nxt[tuple(attach(t, u) for u in v)] += weight
        hist = nxt
        if n < 3:
            continue
        actual = Counter()
        for v, weight in hist.items():
            actual[abs(close(v))] += weight
        assert actual == Counter(counts(n))
        if n <= 6:
            print("length", n, "absolute coefficients", counts(n))
        if n <= 5:
            for chars in product(LETTERS, repeat=n):
                w = "".join(chars)
                value, steps = replay(w)
                assert value == close(segment(w)) == coefficient(expand(w)), w
                assert (abs(value) == 2) == (n % 3 == 0 and set(w) <= set("AD"))
                checks += 1
                peak = max(peak, steps)
    print("distinguishable segments", len(reps), "SK replays", checks, "peak", peak)


if __name__ == "__main__":
    verify()
