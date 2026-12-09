"""Recover the splice quotient using a small fixed set of two-sided probes."""
from collections import Counter
from itertools import combinations, product

from clock_bit import abstract, app
from first_last import JOIN, PAIR, normalize
from shared_state import labels, quotient
from square import rectangle


def separator(rows):
    """A smallest choice of positions distinguishing all distinct rows."""
    size = len(set(rows))
    for k in range(size):
        for positions in combinations(range(len(rows[0])), k):
            if len({tuple(r[j] for j in positions) for r in rows}) == size:
                return positions
    raise AssertionError("each extra position can split an unresolved pair")


def plan(n, h, direct=True):
    rows = tuple(h[i:i+n] for i in range(0, n*n, n))
    cols = tuple(zip(*rows))
    if direct and len(set(h)) == len(set(rows)) * len(set(cols)):
        return ()
    a, b = separator(cols), separator(rows)
    # Pad the shorter list. Any desired pair of coordinates is a valid probe.
    k = max(len(a), len(b))
    return tuple(i*n+j for i, j in zip(a + (0,)*(k-len(a)), b + (0,)*(k-len(b))))


def observe(t, h, probes, direct):
    return labels(((h[x],) if direct else ()) +
                  tuple((h[t[x][p]], h[t[p][x]]) for p in probes)
                  for x in range(len(t)))


def check_small():
    for n in (2, 3):
        table = rectangle(n, n)
        for h in product(range(2), repeat=n*n):
            goal = quotient(n, [h])
            for direct in (False, True):
                probes = plan(n, h, direct)
                assert observe(table, h, probes, direct) == goal
                # Exhaust point sets, independent of the row/column reduction.
                assert not any(observe(table, h, pp, direct) == goal
                               for k in range(len(probes))
                               for pp in combinations(range(n*n), k))
        print(n, "all binary tables verified with and without a direct reading")


def check_four():
    costs = Counter()
    for h in product(range(2), repeat=16):
        rows = [h[i:i+4] for i in range(0, 16, 4)]
        if len(set(rows)) == len(set(zip(*rows))) == 4:
            costs[len(plan(4, h))] += 1
    assert costs == {2: 9672, 3: 24192}
    print("4x4, all sixteen states required, by probe count:", sorted(costs.items()))


def check_sk(probes, table):
    symbols = [abstract("abcd", v) for v in "abcd"]
    points = [normalize(app(PAIR, a, b)) for a, b in product(symbols, repeat=2)]
    assert len(set(points)) == 16
    for p, x in product(probes, range(16)):
        for left, right in ((x, p), (p, x)):
            assert normalize(app(JOIN, points[left], points[right])) == points[table[left][right]]


def families():
    for d in range(1, 5):
        vectors = list(product((0, 1), repeat=d))
        n = len(vectors)
        equality = tuple(a == b for a, b in product(vectors, repeat=2))
        dot = tuple(sum(x*y for x, y in zip(a, b)) % 2
                    for a, b in product(vectors, repeat=2))
        table = rectangle(n, n)
        diagonal = [i*n+i for i in range(n)]
        basis = [diagonal[i] for i, v in enumerate(vectors) if sum(v) == 1]
        for h, probes in [(equality, diagonal[:-1]), (dot, basis)]:
            assert len(set(observe(table, h, probes, True))) == n*n
            if d <= 3:
                assert len(plan(n, h)) == len(probes)
            if d == 2:
                check_sk(probes, table)
        print(n, "states, equality probes, inner product probes:", n*n, n-1, d)


if __name__ == "__main__":
    check_small()
    check_four()
    families()
