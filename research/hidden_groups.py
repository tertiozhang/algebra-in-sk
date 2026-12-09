"""Recover a hidden group from direct SK application under one fixed splice."""
from collections import Counter
from itertools import combinations, permutations, product
from math import isclose, log2

from clock_bit import leaves
from observable_states import READ, normalize
from row_factor import E, associative, compile_states


def lift(m, colors=2):
    n = len(m)
    ids = range(colors*n)
    reset = tuple(i - i % n for i in ids)
    splice = tuple(tuple(reset[i] + j % n for j in ids) for i in ids)
    native = tuple(tuple(reset[i] + m[i % n][j % n] for j in ids) for i in ids)
    assert associative(native)
    assert tuple(native[k] for k in reset) == splice
    return reset, splice, native


def audit_two():
    # Fix the two reset rows and independently try every other cell.
    rows = list(product(range(4), repeat=4))
    a, b = (0, 1, 0, 1), (2, 3, 2, 3)
    hits = {(a, x, b, y) for x, y in product(rows, repeat=2) if associative((a, x, b, y))}
    expected = {lift(((0, 1), r))[2] for r in ((0, 1), (1, 0), (1, 1))}
    assert hits == expected
    assert sum(m[1][0] == 1 for m in hits) == 2


def is_group(m):
    ids = tuple(range(len(m)))
    return (m[0] == ids and all(row[0] == i for i, row in enumerate(m))
            and associative(m) and all(any(m[i][j] == m[j][i] == 0 for j in ids) for i in ids))


def four_groups():
    # Left cancellation forces each remaining row to permute the four labels.
    ids = tuple(range(4))
    choices = [[p for p in permutations(ids) if p[0] == i] for i in ids[1:]]
    hits = {(ids, *rows) for rows in product(*choices) if is_group((ids, *rows))}
    assert len(hits) == 4
    return hits


def audit_four(hits):
    # A separate check without the cancellation filter, after the local identity.
    ids = tuple(range(4))
    found = set()
    for p in product(ids, repeat=9):
        m = (ids,) + tuple((i+1, *p[3*i:3*i+3]) for i in range(3))
        if is_group(m):
            found.add(m)
    assert found == hits


def canonical(m):
    def rename(p):
        return tuple(tuple(p.index(m[i][j]) for j in p) for i in p)
    return min(rename((0, *perm)) for perm in permutations((1, 2, 3)))


def entropy(values):
    counts = Counter(values)
    n = sum(counts.values())
    return sum(c/n * log2(n/c) for c in counts.values())


def probes():
    """Uniform prior over labeled tables. Each query reads one fixed product."""
    models = sorted(four_groups())
    classes = list(map(canonical, models))
    scores = []
    for i, j in product(range(4), repeat=2):
        out = [m[i][j] for m in models]
        gain = entropy(out)
        structure = entropy(classes) + gain - entropy(zip(classes, out))
        scores.append(dict(pair=(i, j), answers=out, labels=gain, classes=structure))
    best = max(s["classes"] for s in scores)
    assert isclose(best, entropy(classes) - 0.5)
    assert [s["pair"] for s in scores if isclose(s["classes"], best)] == [(i, i) for i in (1, 2, 3)]
    assert max(s["labels"] for s in scores) == 1.5
    assert all(s["classes"] < entropy(classes) for s in scores)
    a, b = scores[5], scores[10]
    assert len(set(zip(a["answers"], b["answers"]))) == len(models)
    for s in scores:
        assert any(classes[i] != classes[j] and s["answers"][i] == s["answers"][j]
                   for i, j in combinations(range(len(models)), 2))
    return scores


def build():
    counts = Counter(map(canonical, four_groups()))
    assert sorted(counts.values()) == [1, 3]
    # Name the two groups only after search. Choose 1 as a generator in C4.
    cyclic = tuple(tuple((i+j) % 4 for j in range(4)) for i in range(4))
    assert counts[canonical(cyclic)] == 3
    klein, = [m for m in counts if all(m[i][i] == 0 for i in range(4))]
    assert counts[klein] == 1
    h, b, c = lift(cyclic)
    k, d, v = lift(klein)
    assert (h, b) == (k, d)
    assert all(v[x][x] == h[x] for x in range(8))
    assert c[1][1] == 2 and h[1] == 0
    return dict(reset=h, splice=b, cyclic=c, klein=v, probes=probes())


def replay(data, name):
    # Reduce E x once. Its normal form is a state whose entire row is checked below.
    native = data[name]
    labels, states = compile_states(data["reset"], native)
    actual = []
    for i, x in enumerate(states):
        assert normalize((READ, x)) == labels[i]
        actual.append(states.index(normalize((E, x))))
        assert actual[-1] == data["reset"][i]
        for j, y in enumerate(states):
            assert normalize((x, y)) == states[native[i][j]]
    assert tuple(native[k] for k in actual) == data["splice"]
    print(name, "leaves in", len(states), "state trees:", sum(map(leaves, states)), flush=True)
    return states


if __name__ == "__main__":
    audit_two()
    audit_four(four_groups())
    print("Two colors, four shapes: 36 other cells forced, 4 labeled groups, 2 classes")
    data = build()
    print("Best single product, bits about labels and class:", data["probes"][5])
    for name in ("cyclic", "klein"):
        replay(data, name)
