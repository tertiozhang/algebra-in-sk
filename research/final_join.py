"""Two serial branches fed the same point, with a single final splice."""
from collections import Counter
from itertools import product
from math import comb

from clock_bit import F, T, NOT, abstract, app, leaves
from first_last import PAIR, normalize
from folds import shortest
from merge_cost import gates
from square import compose


def two_values():
    s, t, e, _ = gates(2)
    base = dict(s=s, t=t, e=e, d=(0, 0, 3, 3))
    targets = set(product(range(4), repeat=4))
    winners, histogram = set(), Counter()
    for g in targets:
        serial = shortest(dict(base, g=g))
        rows = {tuple(v // 2 for v in f) for f in serial}
        cols = {tuple(v % 2 for v in f) for f in serial}
        assert rows == cols  # The old swap can be appended to either branch.
        histogram[len(rows) * len(cols)] += 1
        if len(rows) * len(cols) == len(targets):
            winners.add(g)
    assert winners == {g for g in targets if len(set(g)) == 3
                       and (g[0] == g[3] or g[1] == g[2])}
    half = (0, 1, 1, 2)
    serial = shortest(dict(base, g=half))
    joined = {tuple(2*(x//2) + y%2 for x, y in zip(f, g))
              for f in serial for g in serial}
    assert len(serial) == 144 and joined == targets
    assert len(winners) == 48
    print("one final splice, coverage -> number of gates:", sorted(histogram.items()))
    print("half adder: serial", len(serial), "joined", len(joined))
    return half


def check_sk(half):
    a, b = ("p", T), ("p", F)
    gate = abstract("p", app(PAIR, app(a, b, F), app(a, (NOT, b), b)))
    assert leaves(gate) > 0
    pts = [normalize(app(PAIR, u, v)) for u, v in product((F, T), repeat=2)]
    assert len(set(pts)) == 4
    for x, y in zip(pts, half):
        assert normalize(app(gate, x)) == pts[y]
    print("half adder: four SK checks passed")


def extend(n, assignments):
    # A partial injection on points extends to a permutation. The local
    # transposition and the original reversible maps realize every permutation.
    domain = range(n*n)
    missing = iter(sorted(set(domain) - set(assignments.values())))
    perm = tuple(assignments[i] if i in assignments else next(missing) for i in domain)
    assert sorted(perm) == list(domain)
    return perm


def compile_row(n, target, merge):
    """For n >= 3, realize one arbitrary output field by permutations and row merges."""
    assert n >= 3
    domain = range(n*n)
    groups = [[i for i in domain if target[i] == label] for label in range(n)]
    pairs = [(a, b) for group in groups for a, b in zip(group[::2], group[1::2])]
    assert len(pairs) >= n
    plan = {}
    for i, (a, b) in enumerate(pairs[:n]):
        plan[a], plan[b] = i, n+i
    current = compose(merge, extend(n, plan))
    # After the first merge, empty positions can absorb all but one collision.
    while True:
        live = {point: target[i] for i, point in enumerate(current)}
        assert all(live[p] == label for p, label in zip(current, target))
        if len(live) == len(set(target)):
            break
        a, b = next((a, b) for a in live for b in live if a < b and live[a] == live[b])
        holes = sorted(set(domain) - live.keys())
        plan = {a: 0, b: n}
        plan.update(zip(holes, range(1, n)))
        current = compose(merge, compose(extend(n, plan), current))
        assert len(set(current)) == len(live) - 1
    finish = extend(n, {point: label*n for point, label in live.items()})
    return compose(finish, current)


def three_values():
    merge = gates(3)[2]
    count = 0
    for target in product(range(3), repeat=9):
        actual = compile_row(3, target, merge)
        assert tuple(v // 3 for v in actual) == target
        count += 1
    print("3x3, verified one-field programs:", count, "paired maps:", count**2)


def after_loss():
    """Require the two branches to share a non-injective serial prefix."""
    swap, twist, merge, _ = gates(2)
    targets = set(product(range(4), repeat=4))
    for extra, size in [((0, 1, 1, 2), 144), ((0, 1, 1, 3), 112)]:
        serial = shortest(dict(s=swap, t=twist, e=merge, d=(0, 0, 3, 3), g=extra))
        assert len(serial) == size
        rows = {tuple(v // 2 for v in f) for f in serial}
        cols = {tuple(v % 2 for v in f) for f in serial}
        assert len(rows) == len(cols) == 16
        observed = set()
        for prefix in serial:
            if len(set(prefix)) == 4:
                continue
            suffixes = {compose(h, prefix) for h in serial}
            a = {tuple(v // 2 for v in h) for h in suffixes}
            b = {tuple(v % 2 for v in h) for h in suffixes}
            observed.update(tuple(2*x + y for x, y in zip(u, v)) for u, v in product(a, b))
        expected = {f for f in targets if f[0] == f[3] or f[1] == f[2] or
                    (f[0] == f[1] and f[2] == f[3]) or (f[0] == f[2] and f[1] == f[3])}
        assert observed == expected and len(observed) == 136
        assert len(observed - serial.keys()) == 144 - size
        print("serial, after loss, extra maps:", size, len(observed), len(observed - serial.keys()))


def count_after_merge(n):
    """Assign named inputs to each output and count equal-output pairs."""
    assert n >= 3
    total = n*n
    counts = Counter({(0, 0): 1})
    for _ in range(total):
        new = Counter()
        for (used, pairs), count in counts.items():
            remaining = total - used
            for k in range(remaining + 1):
                new[used+k, pairs+k//2] += count * comb(remaining, k)
        counts = new
    assert sum(c for (u, _), c in counts.items() if u == total) == total**total
    return sum(c for (u, p), c in counts.items() if u == total and p >= n)


if __name__ == "__main__":
    check_sk(two_values())
    three_values()
    after_loss()
    assert count_after_merge(3) == 191737449
