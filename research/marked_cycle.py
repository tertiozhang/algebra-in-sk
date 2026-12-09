"""Uniform unary SK maps on a cycle with a fixed Boolean observation."""
from collections import defaultdict
from itertools import product

from analyze import next_sk
from clock_bit import I, K, abstract, app, leaves
from observable_states import READ, normalize, selector
from row_factor import E, encode
from uniform_recovery import builder


def rotations(word):
    return [word[i:] + word[:i] for i in range(len(word))]


def profile(word):
    views = rotations(word)
    d = len(set(views))
    k = next(k for k in range(len(word)) if len({s[:k] for s in views}) == d)
    return d, k


def advance(x, steps):
    for _ in range(steps):
        x = E, x
    return x


def compile_map(word, f):
    """Split on successive observations. Stop as soon as one offset fits the class."""
    n = len(word)
    assert len(f) == n and all(0 <= v < n for v in f)

    def branch(indices, k):
        shifts = {(f[i]-i) % n for i in indices}
        if len(shifts) == 1:
            return advance("x", shifts.pop())
        if k == n:
            return None
        yes = [i for i in indices if word[(i+k) % n] == "1"]
        no = [i for i in indices if word[(i+k) % n] == "0"]
        if not no or not yes:
            return branch(indices, k+1)
        a, b = branch(yes, k+1), branch(no, k+1)
        if a is None or b is None:
            return None
        return app(READ, advance("x", k), a, b)

    expr = branch(range(n), 0)
    return None if expr is None else abstract("x", expr)


def audit():
    # Compare the compiler with every rotation that preserves the marked positions.
    for n in range(1, 5):
        for word in map("".join, product("01", repeat=n)):
            shifts = [k for k, w in enumerate(rotations(word)) if w == word]
            hits = 0
            for f in product(range(n), repeat=n):
                allowed = all(f[(i+k) % n] == (f[i]+k) % n for i in range(n) for k in shifts)
                assert (compile_map(word, f) is not None) == allowed
                hits += allowed
            assert hits == n**profile(word)[0]


def states(word):
    # The public label is a Boolean. The private selector still names an exact state.
    labels = [selector(len(word), i) for i in range(len(word))]
    marks = [K if c == "1" else (K, I) for c in word]
    w = builder(encode(marks), encode(labels[1:] + labels[:1]), (K, I))
    points = [normalize(app(w, w, q)) for q in labels]
    assert len(set(points)) == len(word)
    for i, x in enumerate(points):
        assert normalize((READ, x)) == marks[i]
        assert normalize((E, x)) == points[(i+1) % len(word)]
        for y in points:
            assert normalize((x, y)) == y
    return points


def reset_cost(word):
    points = states(word)
    p = compile_map(word, [0]*len(word))
    steps = []
    for x in points:
        t = p, x
        assert normalize(t, limit=6000) == points[0]
        for k in range(6000):
            v = next(next_sk(t), None)
            if v is None:
                break
            t = v
        assert t == points[0]
        steps.append(k)
    return dict(word=word, leaves=leaves(p), steps=steps)


def build():
    groups = defaultdict(list)
    for word in map("".join, product("01", repeat=8)):
        groups[profile(word)].append(word)
    assert [sum(len(v) for (p, _), v in groups.items() if p == d)
            for d in (1, 2, 4, 8)] == [2, 2, 12, 240]
    assert len(groups[8, 3]) == 16
    assert "00010111" in groups[8, 3] and "10000000" in groups[8, 7]
    assert len({min(rotations(w)) for w in groups[8, 3]}) == 2
    return [dict(period=d, reads=k, maps=8**d, words=words)
            for (d, k), words in sorted(groups.items())]


if __name__ == "__main__":
    audit()
    print([(g["period"], g["reads"], len(g["words"])) for g in build()], flush=True)
    points = states("100")
    for f in product(range(3), repeat=3):
        p = compile_map("100", f)
        for x, j in zip(points, f):
            assert normalize((p, x), limit=900) == points[j]
    print("27 maps, 81 exact outputs", flush=True)
    for word in ("10000000", "00010111"):
        cost = reset_cost(word)
        print(cost, sum(cost["steps"]), flush=True)
