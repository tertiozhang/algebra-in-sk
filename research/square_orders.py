"""An exact finite test for changing the first solution of x² + y² = n."""
from itertools import product
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from diophantine_squares import GAP, SEARCH, XY
from natural_numbers import app, numeral
from number_remainder import wrap
from square_questions import FALSE, INDEX, TRUE, run

M = 12
POINTS = tuple(product(range(M), repeat=2))
PROBE = abstract("txy", app("t", (INDEX, "x"), (INDEX, "y")))


def residue(pair):
    return tuple(z % M for z in pair)


def norm(pair):
    x, y = pair
    return x*x + y*y


def signature(pair):
    n = norm(pair)
    return n % 3, n % (16 if n % 4 == 0 else 8)


def force_pair(m, a, b, closest):
    """A lift of (a,b) that wins the prescribed order, for any modulus."""
    if closest:
        d = (b-a) % m
        x = a + m * (d*d // (4*m) + 1)
        return x, x+d
    return a, b + m * (a*a // (2*m) + 1)


def solutions(n):
    for x in range(isqrt(n//2)+1):
        y = isqrt(n-x*x)
        if x*x + y*y == n:
            yield x, y


def certificate(limit=4000):
    """Keep an edge only when it forces a new equality. Stop on the proof bound."""
    labels = {z: z for z in POINTS}
    target = len(set(map(signature, POINTS)))
    edges = []
    for n in range(limit+1):
        pairs = list(solutions(n))
        if len(pairs) < 2:
            continue
        a, b = pairs[0], pairs[-1]
        u, v = labels[residue(a)], labels[residue(b)]
        if u == v:
            continue
        assert signature(u) == signature(v)
        edges.append((n, a, b))
        labels = {z: u if label == v else label for z, label in labels.items()}
        if len(labels)-len(edges) == target:
            assert all((labels[x] == labels[y]) == (signature(x) == signature(y))
                       for x in POINTS for y in POINTS)
            return edges
    raise RuntimeError("Unknown: local classes still split at the search limit")


def first(edges, accepted):
    return next((n for n, a, b in edges if (residue(a) in accepted) !=
                 (residue(b) in accepted)), None)


def pack(options):
    return abstract("h", app("h", *(wrap(i, options[i]) for i in reversed(range(M)))))


def observer(accepted):
    rows = [pack([TRUE if (i, j) in accepted else FALSE for j in range(M)])
            for i in range(M)]
    return PROBE, pack(rows)


def build():
    leaves(PROBE)
    keys = sorted(set(map(signature, POINTS)))
    return dict(probe=fmt(PROBE).upper(), edges=certificate(),
                classes=[keys.index(signature(p)) for p in POINTS])


def audit():
    for m in range(1, 13):
        for a, b, close in product(range(m), range(m), range(2)):
            x, y = force_pair(m, a, b, close)
            assert (x % m, y % m) == (a, b)
            assert list(solutions(x*x+y*y))[-1 if close else 0] == (x, y)
    assert len(set(map(signature, POINTS))) == 18
    for x, y in product(range(48), repeat=2):
        assert signature((x, y)) == signature(residue((x, y)))
    edges = certificate()
    assert len(edges) == 126 and edges[-1] == (2533, (18, 47), (33, 38))
    # An independent traversal groups actual points by norm before comparing strategies.
    by_n = {}
    end = edges[-1][0]
    for x in range(isqrt(end)+1):
        for y in range(x, isqrt(end-x*x)+1):
            by_n.setdefault(x*x+y*y, []).append((x, y))
    for n, a, b in edges:
        assert a == min(by_n[n])
        assert b == min(by_n[n], key=lambda z: z[1]-z[0])
        test = observer({residue(b)})
        for pair, bit in ((a, False), (b, True)):
            assert run(app(test, *map(numeral, pair)))[0] == bit
    # Every retained edge is indispensable in this particular set of tests.
    for i, (n, a, b) in enumerate(edges):
        adj = {z: set() for z in POINTS}
        for j, (_, x, y) in enumerate(edges):
            if i != j:
                adj[residue(x)].add(residue(y))
                adj[residue(y)].add(residue(x))
        seen, stack = set(), [residue(b)]
        while stack:
            v = stack.pop()
            if v not in seen:
                seen.add(v)
                stack.extend(adj[v])
        assert residue(a) not in seen
        assert first(edges, seen) == n
    for z in POINTS:
        direct = min((n for n, row in by_n.items() if
                      (residue(row[0]) == z) != (residue(row[-1]) == z)), default=None)
        assert first(edges, {z}) == direct
    assert first(edges, {(9, 2)}) == end
    for p in set(map(signature, POINTS)):
        assert first(edges, {z for z in POINTS if signature(z) == p}) is None
    for n in (3, 25, 50, 65, 85):
        accepted = {residue(by_n[n][-1])} if n in by_n else set(POINTS)
        test = observer(accepted)
        answers = [run(app(SEARCH, d, numeral(n), test, FALSE)) for d in (XY, GAP)]
        assert [v for v, _ in answers] == [False, n != 3]
        print("SK search and observation", n, answers)
    test = observer({(9, 2)})
    print("last edge", edges[-1], [run(app(test, *map(numeral, p))) for p in edges[-1][1:]])
    print(len(by_n), "solvable targets,", len(edges), "independent edges, 18 classes")
    print("mod 12 lift bounds", [max(norm(force_pair(M, x, y, close))
                                     for x, y in POINTS) for close in (0, 1)])


if __name__ == "__main__":
    audit()
    build()
