"""Unary tree programs with any positive number of uses of a shared input."""
from functools import lru_cache
from itertools import product

from natural_numbers import app
from sk_engine import reduce_both
from tree_states import CONTEXTS, GRAFT, STATES, TABLE, TAGS, TREES, fold, score

NAMES = "ABCDEFG"
IDENTITY = (0, 1, 2)
ZERO = (6, 6, 6)


def combine(u, v):
    return tuple(TABLE[x][y] for x, y in zip(u, v))


def prefix(t):
    if isinstance(t, str):
        return t
    return "*" + prefix(t[0]) + prefix(t[1])


CONSTANTS = {(i,)*3: prefix(TREES[s]) for i, s in enumerate(STATES)}


@lru_cache(None)
def layer(k):
    """Minimum fixed vertices at exactly k copies, with lexicographic tie break."""
    assert k >= 1
    best = {}

    def offer(key, t):
        old = best.get(key)
        if old is None or (len(t), t) < (len(old), old):
            best[key] = t
            return True
        return False

    if k == 1:
        offer(IDENTITY, "?")
    for j in range(1, k):
        for (u, a), (v, b) in product(layer(j).items(), layer(k-j).items()):
            offer(combine(u, v), "*"+a+b)
    # Close under arbitrary fixed side branches without a size cutoff.
    todo = list(best)
    while todo:
        u = todo.pop()
        for v, b in CONSTANTS.items():
            if offer(combine(u, v), "*"+best[u]+b):
                todo.append(combine(u, v))
            if offer(combine(v, u), "*"+b+best[u]):
                todo.append(combine(v, u))
    return best


def tables(k):
    for f, t in layer(k).items():
        opposite = tuple((x+3) % 6 if x != 6 else 6 for x in f)
        yield f + (opposite if k % 2 else f) + (6,), t


def allowed():
    for f in product(range(7), repeat=3):
        if 6 in f or all((x-i) % 3 == f[0] % 3 for i, x in enumerate(f)):
            yield f


def catalog():
    return {str(k): {"".join(NAMES[x] for x in key): code
                     for key, code in sorted(layer(k).items())} for k in range(1, 5)}


def terms():
    return dict(levels=catalog())


def parse(code):
    tokens = list(reversed(code))

    def read():
        x = tokens.pop()
        if x == "*":
            return (read(), read())
        assert x in ".?"
        return x

    t = read()
    assert not tokens
    return t


# [x] Graft (u x) (v x) = S (S (K Graft) u) v. Every ? receives the same x.
def compile_sk(code):
    return fold(parse(code), ("k", TAGS[0]),
                lambda u, v: app("s", app("s", ("k", GRAFT), u), v),
                (("s", "k"), "k"))


def verify_probes(seen):
    # A baseline of two score tests on each of the six nonzero inputs.
    probes = [(i, j) for i in range(6) for j in range(3)]

    def read(f, i, j):
        v = f[i]
        for _ in range(j):
            v = TABLE[0][v]
        return score(STATES[v])

    fixed = [p for p in probes if p[1] < 2]
    assert len({tuple(read(f, *p) for p in fixed) for f in seen}) == len(seen)
    # Even all tests on other inputs cannot make a single test here sufficient.
    for i, j in probes:
        batch = [p for p in probes if p[0] != i or p[1] == j]
        assert len({tuple(read(f, *p) for p in batch) for f in seen}) < len(seen)
    transcripts = set()
    for f in seen:
        answers = tuple(read(f, i, j) for i in range(3) for j in range(2))
        if any(answers):
            k = next(k for k, a in enumerate(answers) if a)
            answers += (read(f, 3+k//2, k%2),)
        transcripts.add(answers)
    assert len(transcripts) == len(seen)


def verify():
    family = set(allowed())
    assert len(family) == 151
    assert {combine(a, b) for a in family for b in family} <= family
    assert all(combine(a, b) in family and combine(b, a) in family
               for a in family for b in CONSTANTS)
    known = {tuple(STATES.index(s) for s in f) for f in CONTEXTS}
    assert set(dict(tables(1))) == known
    seen = set()
    peak = 0
    for k, size in enumerate((25, 109, 151, 151), 1):
        assert len(layer(k)) == size
        if k >= 3:
            assert set(layer(k)) == family
        before = len(seen)
        for f, t in tables(k):
            assert t.count("?") == k
            seen.add(f)
            program = compile_sk(t)
            for tag, value in zip(TAGS, f):
                out, steps = reduce_both((program, tag), 50000)
                assert out == TAGS[value]
                peak = max(peak, steps)
        print("copies, tables, new", k, size, len(seen)-before)
    assert len(seen) == 301
    assert len(seen | {(i,)*7 for i in range(7)}) == 307
    verify_probes(seen)
    # The parent operation R has period three. The cube in coordinatewise
    # multiplication is x again, so every exact layer embeds two levels up.
    def parent(v):
        return TABLE[0][v]
    def times(x, y):
        return TABLE[x][parent(parent(y))]
    assert all(times(times(i, i), i) == i for i in range(7))
    print("SK peak steps", peak)


if __name__ == "__main__":
    verify()
